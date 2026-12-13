import pytest
from FirstRepo.paginator import Paginator
from unittest.mock import Mock

#  python -m pytest Tests/test_paginator.py

@pytest.fixture
def mock_client():
    client = Mock(spec="FirstRepo.client.PokeClient")
    client.getPage.return_value = {
        "count": 4,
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

class Test_Paginator:
    def setup_method(self,method):
        self.paginator = Paginator(mock_client)

    def test_current(self):
        data = self.paginator.current()
        data.assert_called_once()