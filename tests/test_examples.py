import os, sys, tempfile, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "examples"))
import password_strength, hash_checker, log_parser, ip_tools

class TestExamples(unittest.TestCase):
    def test_weak_vs_strong(self):
        self.assertEqual(password_strength.score("abc")["label"], "weak")
        self.assertIn(password_strength.score("Tr0ub4dor&3-horse!")["label"],
                      ("strong", "excellent"))
    def test_hash_known_value(self):
        with tempfile.NamedTemporaryFile("wb", delete=False) as f:
            f.write(b"abc"); path = f.name
        self.assertTrue(hash_checker.sha256_file(path).startswith("ba7816bf"))
        os.unlink(path)
    def test_log_parser(self):
        counts = log_parser.failed_by_ip(log_parser.SAMPLE)
        self.assertEqual(counts["203.0.113.66"], 2)
    def test_ip_tools(self):
        self.assertEqual(ip_tools.classify("10.0.0.5"), "private")
        self.assertEqual(ip_tools.classify("8.8.8.8"), "public")
        self.assertEqual(len(ip_tools.expand("192.168.1.0/30")), 2)

if __name__ == "__main__":
    unittest.main()
