from dataclasses import dataclass, field


@dataclass
class Pokemon:
    name: str
    id: int
    height: int = 0   # decimetres, as the API gives it
    weight: int = 0   # hectograms, as the API gives it
    types: list = field(default_factory=list)
    stats: dict = field(default_factory=dict)

    @property
    def height_m(self):
        return self.height / 10

    @property
    def weight_kg(self):
        return self.weight / 10

    @classmethod
    def from_json(cls, data):
        return cls(
            name=data["name"],
            id=data["id"],
            height=data.get("height", 0),
            weight=data.get("weight", 0),
            types=[t["type"]["name"] for t in data.get("types", [])],
            stats={s["stat"]["name"]: s["base_stat"] for s in data.get("stats", [])},
        )