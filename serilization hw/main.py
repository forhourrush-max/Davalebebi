import json
from dataclasses import asdict, dataclass
from datetime import date, datetime
from pathlib import Path

students = [
    {"first_name": "ნიკა", "last_name": "ბერიძე", "grades": [90, 85, 88]},
    {"first_name": "ანა", "last_name": "კვარაცხელია", "grades": [100, 95, 98]},
    {"first_name": "გიორგი", "last_name": "მაისურაძე", "grades": [70, 80, 75]},
]

with open("students.json", "w", encoding="utf-8") as f:
    json.dump(students, f, ensure_ascii=False, indent=4)

def load_json(path):
    p = Path(path)
    if not p.exists():
        return []
    try:
        with p.open("r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print("broken json:", p)
        return []

for s in load_json("students.json"):
    grades = s["grades"]
    avg = round(sum(grades) / len(grades), 2) if grades else 0
    print(s["first_name"], avg)

print(load_json("missing.json"))
Path("corrupted.json").write_text('[{"first_name": "ნიკა", "last_name":', encoding="utf-8")
print(load_json("corrupted.json"))

class CustomSerializer(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, datetime):
            return obj.isoformat()
        if isinstance(obj, date):
            return obj.isoformat()
        if isinstance(obj, set):
            return sorted(obj)
        return super().default(obj)

sample_data = {
    "created": datetime(2026, 12, 16, 20, 37, 3),
    "birthday": date(1999, 5, 17),
    "tags": {"python", "json", "backend"},
}
print(json.dumps(sample_data, cls=CustomSerializer))

order = {
    "id": 101,
    "created_at": datetime(2026, 12, 16, 20, 37, 3),
    "items": {"milk", "bread", "apple"},
    "total": 12.5,
}
with open("orders.json", "w", encoding="utf-8") as f:
    json.dump(order, f, cls=CustomSerializer, ensure_ascii=False, indent=4)

def decode_dates(obj):
    for k, v in obj.items():
        if k.endswith("_at") and isinstance(v, str):
            obj[k] = datetime.fromisoformat(v)
    return obj

with open("orders.json", "r", encoding="utf-8") as f:
    loaded_order = json.load(f, object_hook=decode_dates)
print(type(loaded_order["created_at"]), loaded_order)

class Car:
    def __init__(self, brand, model, year, price):
        self.brand = brand
        self.model = model
        self.year = year
        self.price = float(price)

    def to_dict(self):
        return {
            "brand": self.brand,
            "model": self.model,
            "year": self.year,
            "price": self.price,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["brand"], data["model"], data["year"], data["price"])

    def __repr__(self):
        return f"Car({self.brand}, {self.model}, {self.year}, {self.price})"

def parse_car(data):
    if {"brand", "model", "year", "price"}.issubset(data.keys()):
        return Car.from_dict(data)
    return data

cars = [
    Car("Toyota", "Camry", 2020, 18500.0),
    Car("BMW", "X5", 2022, 52000.0),
]
with open("cars.json", "w", encoding="utf-8") as f:
    json.dump([c.to_dict() for c in cars], f, ensure_ascii=False, indent=4)

with open("cars.json", "r", encoding="utf-8") as f:
    print(json.load(f, object_hook=parse_car))

@dataclass
class Course:
    title: str
    credits: int

@dataclass
class Teacher:
    name: str
    courses: list[Course]

t = Teacher(
    name="მარიამ ჭავჭავიძე",
    courses=[Course("Python", 6), Course("Databases", 5)],
)
raw = json.dumps(asdict(t), ensure_ascii=False)
parsed = json.loads(raw)
rebuilt = Teacher(
    name=parsed["name"],
    courses=[Course(**c) for c in parsed["courses"]],
)
print(rebuilt)
