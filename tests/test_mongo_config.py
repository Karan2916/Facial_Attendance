import unittest

from mongo_config import get_mongodb_uri


class MongoConfigTests(unittest.TestCase):
    def test_requires_mongodb_uri(self):
        with self.assertRaisesRegex(RuntimeError, "MONGODB_URI"):
            get_mongodb_uri({})

    def test_returns_trimmed_mongodb_uri(self):
        self.assertEqual(
            get_mongodb_uri({"MONGODB_URI": " mongodb://example/test "}),
            "mongodb://example/test",
        )


if __name__ == "__main__":
    unittest.main()
