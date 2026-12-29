import unittest
from unittest.mock import patch

import ppa_copy_packages


class PPASelectionTests(unittest.TestCase):

    def browse(self, *options):
        argv = ['ppa-copy-packages', '--browse', '-p', 'pkg',
                '-s', 'jammy', '-t', 'noble', *options]
        with patch('sys.argv', argv), patch('webbrowser.open') as open_url:
            with self.assertRaises(SystemExit) as exit:
                ppa_copy_packages.main()
        return exit.exception.code, open_url

    def test_selection(self):
        for options, name in [
            (['--ppa', 'team'], 'ppa'),
            (['--ppa', 'team:daily'], 'daily'),
            (['-O', 'team'], 'ppa'),
            (['--owner', 'team', '--name', 'daily'], 'daily'),
        ]:
            with self.subTest(options=options):
                code, open_url = self.browse(*options)
                self.assertEqual(code, 0)
                open_url.assert_called_once_with(
                    f'https://launchpad.net/~team/+archive/{name}/+packages')

    @patch('sys.stderr')
    def test_invalid_selection(self, stderr):
        for options in [
            [], ['--ppa', ''], ['--ppa', ':daily'], ['--ppa', 'team:'],
            ['--ppa', 'team:daily:extra'], ['--ppa', 'team', '-O', 'other'],
            ['--ppa', 'team:daily', '-N', 'ppa'],
        ]:
            with self.subTest(options=options):
                code, open_url = self.browse(*options)
                self.assertEqual(code, 2)
                open_url.assert_not_called()
