import pytest
import display
from unittest.mock import patch
from models import Pokemon

@pytest.fixture
def page_data():
    return {
        "count": 6,
        "results": [
            {"name": "bulbasaur", "url": "https://pokeapi.co/api/v2/pokemon/1/"},
            {"name": "ivysaur", "url": "https://pokeapi.co/api/v2/pokemon/2/"},
        ],
    }


@pytest.fixture
def pikachu():
    return Pokemon(
        name="pikachu",
        id=25,
        height=4,        # 0.4 m
        weight=60,       # 6.0 kg
        types=["electric"],
        stats={"hp": 35, "attack": 55},
    )

def test_show_page(page_data,capsys):
    display.show_page(page_data,1,2)
    assert capsys.readouterr().out == (        
        "\n--- Page 1 of 2 ---\n"
        " 1. Bulbasaur\n"
        " 2. Ivysaur\n")

def test_show_pokemon(pikachu,capsys):
    display.show_pokemon(pikachu)
    assert capsys.readouterr().out ==(
            "\n#25 Pikachu\n"
        "Height: 0.4 m\n"
        "Weight: 6.0 kg\n"
        "Types:  electric\n"
        "  hp: 35\n"
        "  attack: 55\n")

def test_show_pokemon_unknown_types(capsys):
    display.show_pokemon(Pokemon(name="missingno", id=0, types=[]))
    assert "Types:  unknown" in capsys.readouterr().out

def test_show_menu(capsys):
    display.show_menu()
    out = capsys.readouterr().out
    assert "[n] next" in out
    assert "[q] quit" in out