from dataclasses import dataclass

@dataclass
class Pokemon:
    name: str
    id: int
    types: list[str]
    hp: int

    @classmethod
    def from_api(cls,data):
        return cls(
            name = data["name"],
            id = data["id"],
            types = [t['types']['names'] for t in data['types']],
            hp = next(s['base_stat'] for s in data['stats'] if s['stats']['name'] == "name")
        )