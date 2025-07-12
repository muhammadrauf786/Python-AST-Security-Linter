import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from ast_linter import analyze_file

class TestASTLinter(unittest.TestCase):
    def setUp(self):
        self.test_file = "test_script.py"
        with open(self.test_file, "w") as f:
            f.write("import os\n")
            f.write("user_input = '1+1'\n")
            f.write("print(eval(user_input))\n")
            f.write("os.system('ls -la')\n")
            f.write("import subprocess\n")
            f.write("subprocess.call('echo 1', shell=True)\n")

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_analyze_file(self):
        findings, _ = analyze_file(self.test_file)
        self.assertEqual(len(findings), 3)
        functions = [f['function'] for f in findings]
        self.assertIn("eval", functions)
        self.assertIn("system", functions)
        self.assertIn("subprocess.call", functions)

if __name__ == '__main__':
    unittest.main()
