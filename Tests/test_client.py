import pytest
from unittest.mock import patch, Mock
import FirstRepo.client as client
import requests

class TestPokeClient:
    fake_json = {
    "count": 375,
    "next": "https://pokeapi.co/api/v2/ability/?offset=2&limit=2",
    "previous": None,
    "results": [{
    
      "name": "stench",
      "url": "https://pokeapi.co/api/v2/ability/1/"
  }]
    }

    fake_json_pokemon = {
    "id": 35,
    "name": "clefairy",
    "base_experience": 113,
    "height": 6,
    "is_default": True,
    "order": 64,
    "weight": 75  
    }

    def setup_method(self,method):
        self.client = client.PokeClient()
        self.timeout = client.TIMEOUT
        self.url = client.BASE_URL

    @patch('FirstRepo.client.requests.Session.get')
    def test_getPage_success(self ,mock_get):
        mock_response = Mock()
        mock_response.json.return_value = self.fake_json
        mock_response.status_code = 200
        mock_get.return_value = mock_response
        data = self.client.getPage()
        assert data == self.fake_json
        mock_get.assert_called_once_with(f"{self.url}/pokemon"
                                         ,params={'offset': 0, 'limit': 20}, timeout=self.timeout)
    CALLS = [
        pytest.param("getPage",{"limit":20, "offset":0},{"limit":20, "offset":0},"/pokemon", id="page"),
        pytest.param("getPokemon",{"name":"Pikachu"},None,"/pokemon/pikachu", id="pokemon"),
        pytest.param("getList",{},{"limit":100000},"/pokemon",id="list")
    ]
    @pytest.mark.parametrize("errors",[401,402,404])
    @pytest.mark.parametrize("method, meth_kwargs ,get_kwargs, endpoints",CALLS)
    @patch('FirstRepo.client.requests.Session.get')
    def test_bad_status_codes(self ,mock_get,method,meth_kwargs,get_kwargs,endpoints,errors):
        mock_response = Mock()
        mock_response.status_code = errors
        mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError
        mock_get.return_value = mock_response
        with pytest.raises(requests.exceptions.HTTPError):
            data  = getattr(self.client, method)(**meth_kwargs)
        mock_get.assert_called_once_with(f"{self.url}{endpoints}", params = get_kwargs, timeout = self.timeout)

    @pytest.mark.parametrize("errors",[requests.exceptions.ConnectionError,requests.exceptions.Timeout])
    @pytest.mark.parametrize("method, meth_kwargs ,get_kwargs, endpoints",CALLS)
    @patch('FirstRepo.client.requests.Session.get')
    @patch('FirstRepo.client.time.sleep')
    def test_bad_status_codes(self, mock_sleep, mock_get, method, meth_kwargs, get_kwargs, endpoints, errors):
        mock_get.side_effect = errors
        mock_sleep.return_value = None 
        with pytest.raises(RuntimeError):
            data  = getattr(self.client, method)(**meth_kwargs)
            mock_get.assert_called_once_with(f"{self.url}{endpoints}", params = get_kwargs, timeout = self.timeout)
            assert mock_get.call_count == client.RETRIES

    @pytest.mark.parametrize("id",[35,"clefairy"])
    @patch('FirstRepo.client.requests.Session.get')
    def test_get_pokemon(self,mock_get,id):
        mock_response = Mock()
        mock_response.json.return_value = self.fake_json_pokemon
        mock_response.status_code = 200
        mock_get.return_value = mock_response
        data = self.client.getPokemon(name=id)
        assert data == self.fake_json_pokemon
        mock_get.assert_called_once_with(f"{self.url}/pokemon/{id}",params = None, timeout=self.timeout)

    @patch('FirstRepo.client.requests.Session.get')
    def test_get_list(self, mock_get):
        mock_response = Mock()
        mock_response.json.return_value = self.fake_json
        mock_response.status_code = 200
        mock_get.return_value = mock_response
        data = self.client.getList()
        assert data == [(x["name"],x["url"])for x in self.fake_json["results"]]
        mock_get.assert_called_once_with(f"{self.url}/pokemon", params={"limit": 100000}, timeout=self.timeout)