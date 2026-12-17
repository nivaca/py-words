"""Pruebas de las bibliotecas de X11 que lleva el AppImage: cómo
tools/bundle-appimage.py las saca de los paquetes de Debian, y cómo las
carga packaging/appimage/x11_libs.py (al final del sitecustomize.py de su
Python).  No se descarga nada: los paquetes son de mentira."""

import hashlib
import importlib.util
import io
import os
import sys
import tarfile
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(
    __file__))))                        # el programa, desde cualquier carpeta
import isolate  # noqa: F401,E402  (before anything that reads settings)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
HOOK = os.path.join(ROOT, 'packaging', 'appimage', 'x11_libs.py')


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def fake_deb(files: dict, links: dict) -> bytes:
    """A Debian package with FILES {path: bytes} and LINKS {path: target}
    in its data.tar.xz."""
    data = io.BytesIO()
    with tarfile.open(fileobj=data, mode='w:xz') as t:
        for path, contents in files.items():
            info = tarfile.TarInfo('./' + path)
            info.size = len(contents)
            t.addfile(info, io.BytesIO(contents))
        for path, target in links.items():
            info = tarfile.TarInfo('./' + path)
            info.type = tarfile.SYMTYPE
            info.linkname = target
            t.addfile(info)
    out = b'!<arch>\n'
    for name, body in (('debian-binary', b'2.0\n'),
                       ('data.tar.xz', data.getvalue())):
        out += (f'{name:<16}{0:<12}{0:<6}{0:<6}{100644:<8}'
                f'{len(body):<10}`\n').encode() + body
        if len(body) % 2:
            out += b'\n'
    return out


class Bundle(unittest.TestCase):

    def setUp(self):
        self.ba = load(os.path.join(ROOT, 'tools', 'bundle-appimage.py'),
                       'bundle_appimage_x11')
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        lib = 'usr/lib/x86_64-linux-gnu/'
        self.deb = fake_deb({lib + 'libxcb-cursor.so.0.0.0': b'ELF cursor',
                             'usr/share/doc/libxcb-cursor0/copyright':
                             b'MIT notice',
                             'usr/share/doc/x/README': b'text'},
                            {lib + 'libxcb-cursor.so.0':
                             'libxcb-cursor.so.0.0.0'})
        self.path = os.path.join(self.tmp.name, 'libxcb-cursor0.deb')
        with open(self.path, 'wb') as f:
            f.write(self.deb)
        self.ba.download = lambda url, path: self.path

    def test_libraries_under_their_soname(self):
        self.ba.X11_DEBS = (('pool/x/libxcb-cursor0_0.1_amd64.deb',
                             hashlib.sha256(self.deb).hexdigest()),)
        out = os.path.join(self.tmp.name, 'libs')
        self.ba.x11_libs(out)
        #  (el enlace se sigue; ni el .so.0.0.0 ni el resto del paquete,
        #  salvo su aviso de copyright)
        self.assertEqual(sorted(os.listdir(out)),
                         ['copyright', 'libxcb-cursor.so.0'])
        with open(os.path.join(out, 'copyright', 'libxcb-cursor0'),
                  'rb') as f:
            self.assertEqual(f.read(), b'MIT notice')
        with open(os.path.join(out, 'libxcb-cursor.so.0'), 'rb') as f:
            self.assertEqual(f.read(), b'ELF cursor')

    def test_a_wrong_sum_stops(self):
        self.ba.X11_DEBS = (('pool/x/libxcb-cursor0_0.1_amd64.deb', '0' * 64),)
        with self.assertRaises(OSError):
            self.ba.x11_libs(os.path.join(self.tmp.name, 'libs'))
        #  (y el paquete se borra, para bajarlo otra vez)
        self.assertFalse(os.path.exists(self.path))

    def test_not_a_package(self):
        with self.assertRaises(OSError):
            self.ba.deb_files(b'not an archive')

    def test_the_packages_are_pinned(self):
        for path, sha256 in self.ba.X11_DEBS:
            self.assertTrue(path.startswith('pool/main/'), path)
            self.assertRegex(sha256, r'^[0-9a-f]{64}$')
        self.assertTrue(os.path.isfile(self.ba.X11_HOOK))


class Hook(unittest.TestCase):

    def setUp(self):
        self.hook = load(HOOK, 'x11_hook')
        self.old = os.environ.pop('PY_WORDS_X11_LIBS', None)
        self.addCleanup(self.restore)

    def restore(self):
        if self.old is not None:
            os.environ['PY_WORDS_X11_LIBS'] = self.old

    def test_nothing_without_the_folder(self):
        self.assertEqual(self.hook._py_words_x11_libs(), [])
        self.assertEqual(self.hook._py_words_x11_libs('/no/such/folder'), [])

    def test_the_system_ones_first(self):
        import ctypes.util
        if not ctypes.util.find_library('xkbcommon-x11'):
            self.skipTest('this system lacks the X11 libraries')
        with tempfile.TemporaryDirectory() as folder:
            #  (copias de mentira: si se usaran, ctypes fallaría)
            for name in ('libxcb-cursor.so.0', 'libxkbcommon.so.0',
                         'libxkbcommon-x11.so.0'):
                open(os.path.join(folder, name), 'wb').close()
            self.assertEqual(self.hook._py_words_x11_libs(folder), [])



class Installer(unittest.TestCase):
    """The .run for Linux carries the same libraries and hook."""

    def setUp(self):
        self.bi = load(os.path.join(ROOT, 'tools', 'bundle-installer.py'),
                       'bundle_installer_x11')
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def test_libraries_and_hook(self):
        made = []

        class Fake:                     # (nada se descarga)
            X11_HOOK = HOOK

            @staticmethod
            def x11_libs(folder):
                made.append(folder)
        self.bi.appimage_tools = lambda: Fake
        image = os.path.join(self.tmp.name, 'image')
        python = os.path.join(image, 'python')
        site = self.bi.site_packages(python, 'linux')
        os.makedirs(site)
        #  el sitecustomize.py que ya hubiera se conserva, antes del gancho
        with open(os.path.join(site, 'sitecustomize.py'), 'w') as f:
            f.write('OLD = 1\n')
        self.bi.add_x11_libs(image, python, 'linux')
        self.assertEqual(made, [os.path.join(image, 'x11-libs')])
        with open(os.path.join(site, 'sitecustomize.py')) as f:
            text = f.read()
        self.assertTrue(text.startswith('OLD = 1\n'))
        self.assertIn('def _py_words_x11_libs(', text)
        compile(text, 'sitecustomize.py', 'exec')

    def test_the_command_points_to_them(self):
        self.assertIn('PY_WORDS_X11_LIBS="$root/x11-libs"',
                      self.bi.POSIX_COMMAND)


if __name__ == '__main__':
    unittest.main()
