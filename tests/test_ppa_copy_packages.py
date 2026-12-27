import unittest
from types import SimpleNamespace
from unittest.mock import Mock

from ppa_copy_packages import LaunchpadWrapper


class TestPublishedBinaries(unittest.TestCase):

    def setUp(self):
        self.lp = LaunchpadWrapper('owner', 'ppa')
        self.binary = SimpleNamespace(
            source_package_name='ka-lite-source',
            source_package_version='1.0',
            binary_package_name='ka-lite',
            binary_package_version='1.0',
        )
        self.lp.get_published_binaries = Mock(return_value=[self.binary])

    def test_different_binary_name(self):
        self.assertTrue(self.lp.has_published_binaries(
            'ka-lite-source', '1.0', 'trusty', ['amd64']))

    def test_same_binary_name(self):
        self.binary.source_package_name = 'ka-lite'
        self.assertTrue(self.lp.has_published_binaries(
            'ka-lite', '1.0', 'trusty', ['amd64']))

    def test_binary_from_another_source(self):
        self.assertFalse(self.lp.has_published_binaries(
            'ka-lite', '1.0', 'trusty', ['amd64']))

    def test_match_source_version(self):
        self.binary.binary_package_version = '1.0+b1'
        self.assertTrue(self.lp.has_published_binaries(
            'ka-lite-source', '1.0', 'trusty', ['amd64']))
        self.assertFalse(self.lp.has_published_binaries(
            'ka-lite-source', '1.0+b1', 'trusty', ['amd64']))

    def test_missing_on_one_architecture(self):
        self.lp.get_published_binaries.side_effect = [[self.binary], []]
        self.assertFalse(self.lp.has_published_binaries(
            'ka-lite-source', '1.0', 'trusty', ['amd64', 'i386']))
