import ntpath, os, sys, unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'nxshader'))
import nxs_cache as C


class LongPathTests(unittest.TestCase):
    def windows(self, path):
        with mock.patch.object(C.os, 'name', 'nt'), mock.patch.object(C.os, 'path', ntpath):
            return C.long_path(path)

    def test_drive_path_gets_the_extended_prefix(self):
        p = 'E:\\OrbitalsPCRecomp-0.2.0-base100-windows-x64\\portable-data\\shader-prep\\x\\shard-1\\cache'
        self.assertEqual(self.windows(p), '\\\\?\\' + p)

    def test_unc_and_prefixed_paths(self):
        self.assertEqual(self.windows('\\\\nas\\games\\kit'), '\\\\?\\UNC\\nas\\games\\kit')
        self.assertEqual(self.windows('\\\\?\\E:\\kit'), '\\\\?\\E:\\kit')

    def test_other_systems_are_unchanged(self):
        with mock.patch.object(C.os, 'name', 'posix'):
            self.assertEqual(C.long_path('/tmp/x/../y'), '/tmp/x/../y')


if __name__ == '__main__':
    unittest.main()
