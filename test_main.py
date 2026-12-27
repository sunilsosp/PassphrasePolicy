import unittest
from main import evaluate
class TestPolicy(unittest.TestCase):
    def test_weak(self):
        self.assertFalse(evaluate("password")["policy_passed"])
    def test_long_sample(self):
        self.assertTrue(evaluate("example-sample-phrase-42")["policy_passed"])
    def test_repeated(self):
        self.assertFalse(evaluate("a"*30)["policy_passed"])
