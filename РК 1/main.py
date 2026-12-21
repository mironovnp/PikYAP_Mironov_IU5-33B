from operator import itemgetter


class House:
    """Дом"""
    def __init__(self, id, name, floors, street_id):
        self.id = id
        self.name = name
        self.floors = floors
        self.street_id = street_id


class Street:
    """Улица"""
    def __init__(self, id, name):
        self.id = id
        self.name = name


class HouseStreet:
    """Связь домов и улиц для отношения многие-ко-многим"""
    def __init__(self, house_id, street_id):
        self.house_id = house_id
        self.street_id = street_id


streets = [
    Street(1, "Арбат"),
    Street(2, "Тверская"),
    Street(3, "Садовая"),
]

houses = [
    House(1, "Александровский", 9, 1),
    House(2, "Бастион", 5, 1),
    House(3, "Аврора", 16, 2),
    House(4, "Грандъ", 3, 2),
    House(5, "Атлант", 12, 3),
]

houses_streets = [
    HouseStreet(1, 1),
    HouseStreet(1, 3),
    HouseStreet(2, 1),
    HouseStreet(3, 2),
    HouseStreet(3, 1),
    HouseStreet(4, 2),
    HouseStreet(5, 3),
    HouseStreet(5, 2),
]


def main():
    # Соединение данных один-ко-многим по полю street_id
    one_to_many = [
        (house.name, house.floors, street.name)
        for street in streets
        for house in houses
        if house.street_id == street.id
    ]

    # Соединение данных многие-ко-многим через класс HouseStreet
    many_to_many_temp = [
        (street.name, street.id, link.house_id)
        for street in streets
        for link in houses_streets
        if street.id == link.street_id
    ]

    many_to_many = [
        (house.name, street_name)
        for street_name, street_id, house_id in many_to_many_temp
        for house in houses
        if house.id == house_id
    ]

    print("Задание B1")
    houses_starting_with_a = list(filter(lambda house: house[0].startswith("А"), one_to_many))
    res_11 = [(name, street_name) for name, _, street_name in houses_starting_with_a]
    print(res_11)

    print("\nЗадание B2")
    min_floors_by_street = []
    for street in streets:
        street_houses = list(filter(lambda house: house[2] == street.name, one_to_many))
        if len(street_houses) > 0:
            floors = [floors_count for _, floors_count, _ in street_houses]
            min_floor = min(floors)
            min_floors_by_street.append((street.name, min_floor))
    print(sorted(min_floors_by_street, key=itemgetter(1)))

    print("\nЗадание B3")
    print(sorted(many_to_many, key=itemgetter(0)))


if __name__ == "__main__":
    main()
