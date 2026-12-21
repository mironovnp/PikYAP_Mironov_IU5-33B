class Unique(object):
    def __init__(self, items, **kwargs):
        self.items = iter(items)
        self.ignore_case = kwargs.get('ignore_case', False)
        self.used = set()

    def __next__(self):
        for item in self.items:
            value = item.lower() if self.ignore_case and isinstance(item, str) else item
            if value not in self.used:
                self.used.add(value)
                return item
        raise StopIteration

    def __iter__(self):
        return self


if __name__ == '__main__':
    data = [1, 1, 1, 2, 2, 3, 3]
    print(list(Unique(data)))

    data = ['a', 'A', 'b', 'B', 'a', 'A']
    print(list(Unique(data)))
    print(list(Unique(data, ignore_case=True)))
