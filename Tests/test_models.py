import pytest
from models import Pokemon

def test_model():
    fake_json = {
        "name":"Pikachu",
        "id":1,
        "height":1.6,
        "weight":10,
        "types":[
        {
        "slot": 1,
        "type": {
            "name": "fairy",
            "url": "https://pokeapi.co/api/v2/type/18/"
        }
        }
        ],
        "stats": [
            {
            "base_stat": 70,
            "effort": 2,
            "stat": {
                "name": "hp",
                "url": "https://pokeapi.co/api/v2/stat/1/"
            }
            },
            {
            "base_stat": 45,
            "effort": 0,
            "stat": {
                "name": "attack",
                "url": "https://pokeapi.co/api/v2/stat/2/"
            }
            }
        ]}
    x = Pokemon.from_json(fake_json)
    assert x.name == "Pikachu"
    assert x.id == 1
    assert x.height == 1.6
    assert x.weight == 10
    assert x.types == ["fairy"]
    assert x.stats == {"hp":70,"attack":45}

def test_correct_defaults():
    x = Pokemon(name ="name", id = 3)
    assert x.height == 0
    assert x.weight == 0
    assert x.types == []
    assert x.stats == {}

def test_from_json_missing_required_key():
    with pytest.raises(KeyError):
        Pokemon.from_json({"id": 3})