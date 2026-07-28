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


if __name__ == "__main__":
    unittest.main()
