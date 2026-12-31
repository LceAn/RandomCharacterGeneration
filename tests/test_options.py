from pathlib import Path
import string
import subprocess
import sys
import tempfile
import unittest

import password_generator as gen


class Options(unittest.TestCase):
    def test_forbidden_characters_apply_to_every_group(self):
        for _ in range(8):
            value = gen.generate_password(64, exclude="aZ$4", exclude_ambiguous=True)
            self.assertFalse(set(value) & set("aZ$40O1lI"))
            for group in (string.ascii_lowercase, string.ascii_uppercase,
                          string.digits, string.punctuation):
                self.assertTrue(set(group) & set(value))
        with self.assertRaises(ValueError):
            gen.generate_password(18, exclude=string.digits)
        with self.assertRaises(ValueError):
            gen.generate_password(18, exclude=string.ascii_lowercase)

    def test_wordlist_parsing(self):
        words = [f"词{i}" for i in range(300)]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "words.txt"
            path.write_text("\n".join(words + ["", "词1", " 词2 "]), encoding="utf-8-sig")
            parsed = gen.load_words(path)
            self.assertEqual(parsed, tuple(words))
            result = gen.generate_phrase(parsed, 7, ".")
            self.assertEqual(len(result.split(".")), 7)
            self.assertTrue(set(result.split(".")) <= set(parsed))
            for bad in ("one\n" * 500, "\n".join(words + ["two words"]), " "):
                path.write_text(bad, encoding="utf-8")
                with self.assertRaises(ValueError):
                    gen.load_words(path)

    def test_phrase_validation(self):
        words = tuple(f"word{i}" for i in range(256))
        for count, separator in [(0, "-"), (1, "-"), (8, "\n"), (6, ""), (5, "w")]:
            with self.subTest(count=count, separator=separator), self.assertRaises(ValueError):
                gen.generate_phrase(words, count, separator)
        with self.assertRaises(ValueError):
            gen.generate_phrase(("x",) * 512)

    def test_cli_batch_and_conflict_no_partial_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "words.txt"
            path.write_text("\n".join(f"token{i}" for i in range(300)), encoding="utf-8")
            cmd = [sys.executable, str(Path(gen.__file__).with_name("PassRandom.py")),
                   "--wordlist", str(path), "--words", "8", "--separator", ".", "-n", "3"]
            ok = subprocess.run(cmd, capture_output=True, text=True)
            self.assertEqual(ok.returncode, 0, ok.stderr)
            self.assertEqual([len(s.split(".")) for s in ok.stdout.splitlines()], [8] * 3)
            for extra in (["-l", "16"], ["--no-digits"], ["--exclude", "t"]):
                fail = subprocess.run(cmd + extra, capture_output=True, text=True)
                self.assertNotEqual(fail.returncode, 0)
                self.assertEqual(fail.stdout, "")
