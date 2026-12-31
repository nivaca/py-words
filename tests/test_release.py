"""Pruebas de tools/release.py --keep-in-dist: al final de una publicación,
dist/ guarda el zip más nuevo, en lugar de los viejos, borra el código
fuente del depósito que quede de antes (.tar.gz) y deja lo demás que haya
allí (el RPM) como estaba.  También, que --no-zenodo llegue al script de
py-words para Android.

No publican nada: llaman la función en una carpeta temporal.
"""

import contextlib
import io
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import release  # noqa: E402


class KeepInDist(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name
        self.dist = os.path.join(self.root, 'dist')

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, path, text):
        path = os.path.join(self.root, path)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w') as f:
            f.write(text)

    def keep(self):
        with contextlib.redirect_stdout(io.StringIO()), \
                contextlib.redirect_stderr(io.StringIO()):
            return release.keep_in_dist(self.root)

    def test_newest_replace_the_old(self):
        for made, _ in release.KEPT:
            self.write(made, 'new')
        self.write('dist/py-words-v.0.1.zip', 'old')
        self.write('dist/py-words-0.1-source.tar.gz', 'old')
        self.write('dist/py-words-0.1-1.fc45.noarch.rpm', 'rpm')
        self.assertEqual(self.keep(), 0)
        self.assertEqual(
            sorted(os.listdir(self.dist)),
            sorted(['py-words-0.1-1.fc45.noarch.rpm',
                    os.path.basename(release.ZIP)]))
        with open(os.path.join(self.dist,
                               os.path.basename(release.ZIP))) as f:
            self.assertEqual(f.read(), 'new')

    def test_a_missing_zip_fails(self):
        self.assertEqual(self.keep(), 1)

    def test_only_the_zip_is_kept(self):
        # El código fuente del depósito ya no va a dist/
        self.assertEqual([made for made, _ in release.KEPT], [release.ZIP])

    def test_the_release_ends_with_it(self):
        """clean_up plans --keep-in-dist before it deletes build/."""
        steps = []
        fake = type('Fake', (), {'plan': lambda self, *a: steps.append(a)})()
        release.Release.clean_up(fake)
        self.assertIn('--keep-in-dist', steps[0])
        self.assertEqual(steps[1][1], 'rm')



class Planned(Exception):
    """Stops the release right after it chose its files."""


class Flatpak(unittest.TestCase):
    """The releases have no Flatpak, unless --flatpak asks for it."""

    def files(self, *argv):
        chosen = []

        def check(self):
            chosen.extend(self.files)
            raise Planned
        # (sin rpmspec ni herramientas: solo la elección de los archivos)
        old_check, old_rpm = release.Release.check, release.rpm
        release.Release.check, release.rpm = check, lambda: 'x.noarch.rpm'
        try:
            with self.assertRaises(Planned):
                release.main(['--dry-run', '--no-android', *argv])
        finally:
            release.Release.check, release.rpm = old_check, old_rpm
        return chosen

    def test_none_by_default(self):
        self.assertNotIn(release.FLATPAK, self.files())

    def test_only_when_asked(self):
        self.assertIn(release.FLATPAK, self.files('--flatpak'))


class AndroidCommand(unittest.TestCase):
    """The command that release.py gives to update-py-words.py."""

    def command(self, **flags):
        args = dict(no_android=False, dry_run=False, yes=True,
                    no_zenodo=False)
        args.update(flags)
        fake = type('Fake', (), {})()
        fake.args = type('Args', (), args)()
        seen = []

        # en lugar de correrlo, se guarda la orden
        def run(command, **kw):
            seen.append(command)
            return type('Done', (), {'returncode': 0})()
        old_run, old_isfile = release.subprocess.run, release.os.path.isfile
        release.subprocess.run = run
        release.os.path.isfile = lambda path: True
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                release.Release.android(fake)
        finally:
            release.subprocess.run, release.os.path.isfile = old_run, old_isfile
        return seen[0]

    def test_no_zenodo_goes_on(self):
        # Zenodo en pausa: la app tampoco sube allí
        self.assertIn('--no-zenodo', self.command(no_zenodo=True))

    def test_zenodo_by_default(self):
        self.assertNotIn('--no-zenodo', self.command())


if __name__ == '__main__':
    unittest.main()
