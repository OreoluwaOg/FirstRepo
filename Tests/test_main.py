import pytest
from unittest.mock import patch, Mock
import requests
import main

# python -m pytest FirstRepo/Tests/test_main.py

@pytest.fixture
def mock_class(mock_client):
    mock_client.session = Mock()
    with patch ("main.PokeClient",return_value = mock_client):
        yield mock_client

@pytest.fixture
def mock_pagin(mock_client):
    with patch("main.Paginator"):
        yield main.Paginator(mock_client)
   
@patch("builtins.input", side_effect = ["q"])
def test_close_function(mock_input,mock_class,mock_client):
    main.run()
    mock_client.session.close.assert_called_once()

@patch("builtins.input", side_effect = ["n","q"])
def test_next_page(mock_input,mock_class,mock_pagin):
    main.run()
    mock_pagin.nextPage.assert_called_once()

@patch("builtins.input", side_effect = ["p","q"])
def test_prev_page(mock_input,mock_class,mock_pagin):
    main.run()
    mock_pagin.prevPage.assert_called_once()

@patch("builtins.input", side_effect = ["g","34","q"])
def test_go_to_page(mock_input,mock_class,mock_pagin):
    main.run()
    mock_pagin.goToPage.assert_called_once_with(34)

@patch("builtins.input", side_effect = ["s","stench","q"])
def test_search_pokemon(mock_input,mock_class,mock_client,capsys):
    mock_client.getList.return_value = [("stench", "https://pokeapi.co/api/v2/pokemon/1/")]
    main.run()
    mock_client.getList.assert_called_once()
    assert "Stench (ID: 1)" in capsys.readouterr().out

@patch("builtins.input", side_effect = ["s","zxcdsdc","q"])
def test_could_not_get_list(mock_input,mock_class,mock_client,capsys):
    mock_client.getList.side_effect = RuntimeError
    main.run()
    mock_client.getList.assert_called_once()
    assert "Could not search for Pokemon" in capsys.readouterr().out

@patch("builtins.input", side_effect = ["s","zxcdsdc","q"])
def test_not_found(mock_input,mock_class,mock_client,capsys):
    mock_client.getList.return_value = [("stench", "https://pokeapi.co/api/v2/pokemon/1/")]
    main.run()
    mock_client.getList.assert_called_once()
    assert "No matches found for" in capsys.readouterr().out

fake_json_pokemon = {
    "id": 35,
    "name": "clefairy",
    "base_experience": 113,
    "height": 6,
    "is_default": True,
    "order": 64,
    "weight": 75  
}
@patch("builtins.input",side_effect = ["v","clefairy","q"])
@patch("main.display")
def test_view_pokemon(display,mock_input,mock_class,mock_client):
    mock_client.getPokemon.return_value = fake_json_pokemon
    main.run()
    mock_client.getPokemon.assert_called_once()
    display.show_pokemon.assert_called_once()

@patch("builtins.input",side_effect = ["v","dfsad","q"])
def test_cant_get_pokemon(mock_input,mock_class,mock_client,capsys):
    mock_client.getPokemon.side_effect = requests.exceptions.HTTPError
    main.run()
    mock_client.getPokemon.assert_called_once()
    assert "No Pokemon called" in capsys.readouterr().out

@patch("builtins.input",side_effect = ["v","dfsad","q"])
def test_load_pokemon_error(mock_input,mock_class,mock_client,capsys):
    mock_client.getPokemon.side_effect = RuntimeError
    main.run()
    mock_client.getPokemon.assert_called_once()
    assert "Could not load that Pokemon" in capsys.readouterr().out

@patch("builtins.input", side_effect=["n", "q"])
def test_next_on_last_page(mock_input, mock_pagin, capsys):
    mock_pagin.nextPage.return_value = False
    main.run()
    assert "last page" in capsys.readouterr().out

@patch("builtins.input", side_effect=["g", "abc", "q"])
def test_go_to_page_not_a_number(mock_input, mock_pagin, capsys):
    main.run()
    mock_pagin.goToPage.assert_not_called()
    assert "Enter a page between" in capsys.readouterr().out

@patch("builtins.input", side_effect=["x", "q"])
def test_unknown_option(mock_input, mock_pagin, capsys):
    main.run()
    assert "Unknown option." in capsys.readouterr().out

def test_page_load_error(mock_pagin, capsys):
    mock_pagin.current.side_effect = RuntimeError("down")
    main.run()
    assert "Could not load the page" in capsys.readouterr().out