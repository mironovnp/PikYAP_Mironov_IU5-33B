from operator import itemgetter

class House:
    def __init__(self, id, name, floors, street_id):
        self.id = id
        self.name = name
        self.floors = floors
        self.street_id = street_id

class Street:
    def __init__(self, id, name):
        self.id = id
        self.name = name

class HouseStreet:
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
    House(4, "Гранд", 3, 2),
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

def get_one_to_many(houses, streets):
    return [
        (house.name, house.floors, street.name)
        for street in streets
        for house in houses
        if house.street_id == street.id
    ]

def query_b1(houses, streets):
    one_to_many = get_one_to_many(houses, streets)
    return [(name, street_name) for name, _, street_name in one_to_many
            if name.startswith("А")]

def query_b2(houses, streets):
    one_to_many = get_one_to_many(houses, streets)
    min_floors_by_street = []
    for street in streets:
        floors = [floors_count for _, floors_count, street_name in one_to_many
                  if street_name == street.name]
        if floors:
            min_floors_by_street.append((street.name, min(floors)))
    return sorted(min_floors_by_street, key=itemgetter(1))

def query_b3(houses, streets, houses_streets):
    many_to_many_temp = [
        (street.name, link.house_id)
        for street in streets
        for link in houses_streets
        if street.id == link.street_id
    ]
    many_to_many = [
        (house.name, street_name)
        for street_name, house_id in many_to_many_temp
        for house in houses
        if house.id == house_id
    ]
    return sorted(many_to_many, key=itemgetter(0))

def main():
    print("Задание B1")
    print(query_b1(houses, streets))

    print("\nЗадание B2")
    print(query_b2(houses, streets))

    print("\nЗадание B3")
    print(query_b3(houses, streets, houses_streets))

if __name__ == "__main__":
    main()
