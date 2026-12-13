
import unittest
import tempfile
import json

from src.scanner import load_dependencies


class TestDependencyScanner(unittest.TestCase):

    def test_load_valid_dependencies(self):
        data = {
            "project_name": "test-project",
            "ecosystem": "PyPI",
            "dependencies": [
                {"name": "requests", "version": "2.31.0"},
                {"name": "flask", "version": "3.0.0"}
            ]
        }

        with tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".json",
            encoding="utf-8"
        ) as file:

            json.dump(data, file)
            file.flush()

            result = load_dependencies(file.name)

        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["name"], "requests")

    def test_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            load_dependencies("does-not-exist.json")

    def test_invalid_json_structure(self):
        data = {
            "project_name": "test-project",
            "ecosystem": "PyPI",
            "dependencies": "not-a-list"
        }

        with tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".json",
            encoding="utf-8"
        ) as file:

            json.dump(data, file)
            file.flush()

            with self.assertRaises(ValueError):
                load_dependencies(file.name)


if __name__ == "__main__":
    unittest.main()
