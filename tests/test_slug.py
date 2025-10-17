import unittest
from app.slug import slugify

class TestSlug(unittest.TestCase):
    def test_slug(self):
        self.assertEqual(slugify('Core API v2!'), 'core-api-v2')
