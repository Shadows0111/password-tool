import unittest

from parola_araci import (
    analyze,
    calculate_entropy,
    generate_password,
    has_repeat,
    has_sequence,
)


class PasswordToolkitTests(unittest.TestCase):
    def test_common_password_is_very_weak(self):
        self.assertLess(analyze("123456")["score"], 30)

    def test_strong_password_gets_high_score(self):
        self.assertGreaterEqual(analyze("kT9#vLq2@xZp7!mW")["score"], 70)

    def test_sequence_and_repeat_detection(self):
        self.assertTrue(has_sequence("abc"))
        self.assertTrue(has_sequence("xx321yy"))
        self.assertFalse(has_sequence("a1c9"))
        self.assertTrue(has_repeat("baaab"))
        self.assertFalse(has_repeat("abab"))

    def test_entropy_grows_with_length(self):
        self.assertGreater(calculate_entropy("abcdefghij"),
                           calculate_entropy("abcde"))

    def test_generated_password_length(self):
        self.assertEqual(len(generate_password(20)), 20)

    def test_generated_password_contains_all_types(self):
        for _ in range(50):
            password = generate_password(12)
            self.assertTrue(any(c.islower() for c in password))
            self.assertTrue(any(c.isupper() for c in password))
            self.assertTrue(any(c.isdigit() for c in password))
            self.assertTrue(any(not c.isalnum() for c in password))

    def test_too_short_length_raises_error(self):
        with self.assertRaises(ValueError):
            generate_password(2)


if __name__ == "__main__":
    unittest.main()
