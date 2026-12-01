import unittest
from work_items import WorkItems


class WorkItemTests(unittest.TestCase):
    def test_create_and_complete_preserve_identity(self):
        service = WorkItems()
        first = service.create('  Review  ')
        second = service.create('Another')
        self.assertNotEqual(first.id, second.id)
        self.assertEqual(service.complete(first.id).title, 'Review')
        self.assertTrue(service.complete(first.id).done)
        self.assertFalse(first.done)

    def test_reject_invalid_titles(self):
        for title in (None, '', '  ', 'a' * 121, 123):
            with self.subTest(title=title), self.assertRaises(ValueError):
                WorkItems().create(title)

    def test_missing_and_invalid_ids(self):
        service = WorkItems()
        with self.assertRaises(KeyError):
            service.complete(1)
        for value in (True, 0, -1, '1'):
            with self.subTest(value=value), self.assertRaises(ValueError):
                service.complete(value)
