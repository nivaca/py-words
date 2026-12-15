"""Pruebas de las novedades (news.py): las copias de data/news/ al día con
los README, y su lectura por versiones, en cada idioma."""

import os
import subprocess
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(
    __file__))))                        # el programa, desde cualquier carpeta
import isolate  # noqa: E402,F401  (before anything that reads settings)

import interface  # noqa: E402
import news  # noqa: E402
from version import VERSION  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


class NewsTests(unittest.TestCase):

    def test_copies_up_to_date(self):
        #  si falla: python3 tools/news.py, tras escribir las notas
        done = subprocess.run([sys.executable,
                               os.path.join(ROOT, 'tools', 'news.py'),
                               '--check'], capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)

    def test_every_language(self):
        #  un archivo por idioma de la interfaz, con esta versión primero
        for code in ['en', *interface.files()]:
            notes = news.read(code)
            self.assertEqual(notes[0][0], VERSION, code)
            self.assertTrue(notes[0][1], code)
            self.assertEqual(notes[-1][0], '1.0', code)
            self.assertEqual(len(notes), len(news.read('en')), code)

    def test_versions(self):
        text = ('- 2.1:\n'
                '  - One thing, on two\n'
                '    lines.\n'
                '  - Another, with `code`.\n'
                '- 2.0: all at once.\n')
        self.assertEqual(news.versions(text), [
            ('2.1', ['One thing, on two lines.', 'Another, with `code`.']),
            ('2.0', ['all at once.'])])

    def test_html_and_plain(self):
        notes = [('2.1', ['See <https://example.org/a>, `<text>` & more.'])]
        page = news.as_html(notes)
        self.assertIn('<h3>2.1</h3>', page)
        self.assertIn('<a href="https://example.org/a">', page)
        self.assertIn('<code>&lt;text&gt;</code> &amp; more', page)
        self.assertEqual(news.plain(notes[0][1][0]),
                         'See https://example.org/a, <text> & more.')

    def test_section(self):
        readme = ('Intro\n=====\n\ntext\n\nVersion\n-------\n\n'
                  '- 1.1:\n  - New.\n- 1.0: first.\n\nNext\n----\n\nmore\n')
        self.assertEqual(news.section(readme, 'Version'),
                         '- 1.1:\n  - New.\n- 1.0: first.\n')

    def test_unknown_language_is_english(self):
        self.assertEqual(news.read('xx'), news.read('en'))


if __name__ == '__main__':
    unittest.main()
