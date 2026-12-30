import string
import unittest

from password_generator import generate_password


class GeneratePasswordTests(unittest.TestCase):
    def test_length_and_selected_groups(self) -> None:
        password = generate_password(24)
        self.assertEqual(len(password), 24)
        self.assertTrue(any(character.islower() for character in password))
        self.assertTrue(any(character.isupper() for character in password))
        self.assertTrue(any(character.isdigit() for character in password))
        self.assertTrue(any(character in string.punctuation for character in password))

    def test_can_use_lowercase_only(self) -> None:
        password = generate_password(12, include_uppercase=False, include_symbols=False, include_digits=False)
        self.assertTrue(password.islower())
        self.assertTrue(password.isalpha())

    def test_rejects_invalid_length(self) -> None:
        with self.assertRaises(ValueError):
            generate_password(3)

    def test_readable_password_preserves_each_enabled_group(self):
        for length in (4, 32, 128):
            password = generate_password(length, exclude_ambiguous=True)
            self.assertEqual(len(password), length)
            self.assertFalse(set(password) & set("0O1lI"))
            for group in (string.ascii_lowercase, string.ascii_uppercase,
                          string.digits, string.punctuation):
                self.assertTrue(set(group) & set(password))

    def test_readable_mode_respects_disabled_groups(self):
        password = generate_password(48, include_uppercase=False, include_digits=False,
                                     include_symbols=False, exclude_ambiguous=True)
        self.assertLessEqual(set(password), set(string.ascii_lowercase) - {"l"})


if __name__ == "__main__":
    unittest.main()
