import unittest
from password_strength_checker import score_password
class T(unittest.TestCase):
    def test_weak(self): self.assertIn(score_password("password")["label"], ("very weak","weak"))
    def test_strong(self): self.assertGreater(score_password("Tr7!qZ9#mK2$xL8p")["entropy_bits"], 75)
if __name__ == "__main__": unittest.main()
