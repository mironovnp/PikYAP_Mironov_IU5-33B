goods = [
    {'title': 'Ковер', 'price': 2000, 'color': 'green'},
    {'title': 'Диван для отдыха', 'price': 5300, 'color': 'black'}
]
# field(goods, 'title') должен выдавать 'Ковер', 'Диван для отдыха'
# field(goods, 'title', 'price') должен выдавать словари с названием и ценой.


def field(items, *args):
    assert len(args) > 0

    for item in items:
        if len(args) == 1:
            if item.get(args[0]) is not None:
                yield item.get(args[0])
        else:
            result = {key: item.get(key) for key in args if item.get(key) is not None}
            if result:
                yield result


if __name__ == '__main__':
    print(list(field(goods, 'title')))
    print(list(field(goods, 'title', 'price')))
