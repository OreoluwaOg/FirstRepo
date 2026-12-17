import pytest
from unittest.mock import patch, Mock
from client import PokeClient
from paginator import Paginator

@pytest.fixture
def mock_client():
    client = Mock(spec=PokeClient)
    client.getPage.return_value = {
        "count": 6,
        "results": [
            {
            "name": "stench",
            "url": "https://pokeapi.co/api/v2/ability/1/"
            },
            {
            "name": "drizzle",
            "url": "https://pokeapi.co/api/v2/ability/2/"
            },
            {
            "name": "stench",
            "url": "https://pokeapi.co/api/v2/ability/1/"
            },
            {
            "name": "drizzle",
            "url": "https://pokeapi.co/api/v2/ability/2/"
            },
            {
            "name": "stench",
            "url": "https://pokeapi.co/api/v2/ability/1/"
            },
            {
            "name": "drizzle",
            "url": "https://pokeapi.co/api/v2/ability/2/"
            } 
        ]
    }
    return client