import hashlib
import unittest


class HashTest(unittest.TestCase):
    def test_hash_is_stable(self) -> None:
        # A placeholder value for the test only, never a real credential.
        password = "correct horse battery staple"
        self.assertEqual(len(hashlib.sha256(password.encode()).hexdigest()), 64)
