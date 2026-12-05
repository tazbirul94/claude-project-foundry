"""Runnable vertical-slice teaching example. In-memory, single process, no auth or API."""
from dataclasses import dataclass


@dataclass(frozen=True)
class WorkItem:
    id: int
    title: str
    done: bool = False


class WorkItems:
    def __init__(self):
        self._items = {}
        self._next_id = 1

    def create(self, title):
        if not isinstance(title, str) or not 1 <= len(title.strip()) <= 120:
            raise ValueError('title must contain 1..120 non-whitespace characters')
        item = WorkItem(self._next_id, title.strip())
        self._items[item.id] = item
        self._next_id += 1
        return item

    def complete(self, identifier):
        if type(identifier) is not int or identifier <= 0:
            raise ValueError('id must be a positive integer')
        item = self._items[identifier]
        updated = WorkItem(item.id, item.title, True)
        self._items[identifier] = updated
        return updated


if __name__ == '__main__':
    service = WorkItems()
    print(service.complete(service.create('Review an evidence-backed slice').id))
