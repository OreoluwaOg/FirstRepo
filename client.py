import time
import logging
import requests

BASE_URL = "https://pokeapi.co/api/v2"
RETRIES = 3      # total attempts per request
TIMEOUT = 10     # seconds to wait for a response
BACKOFF = 1      # seconds; waits 1s, then 2s, ... between attempts

logger = logging.getLogger(__name__)

class PokeClient:
    def __init__(self):
        self.session = requests.Session()
        self.pokemon_list = []

    def _get(self, url, params=None):
        """GET with retries on connection errors, timeouts, 429s and 5xx."""
        for attempt in range(1, RETRIES + 1):
            try:
                response = self.session.get(url, params=params, timeout=TIMEOUT)
                response.raise_for_status()
                logger.info(f"Request successful: {url}")
                return response.json()
            except (requests.exceptions.ConnectionError,
                    requests.exceptions.Timeout) as error:
                if error == requests.exceptions.ConnectionError:
                    logger.warning(f"Connection error occurred. Retrying in {BACKOFF * attempt} seconds...")
                elif error == requests.exceptions.Timeout:
                    logger.warning(f"Timeout occurred. Retrying in {BACKOFF * attempt} seconds...")
                pass  # retry on connection errors and timeouts
            except requests.exceptions.HTTPError as error:
                if response.status_code == 429:
                    # Too many requests; wait and retry
                    logger.warning(f"Rate limited by server. Retrying in {BACKOFF * attempt} seconds...")
                    time.sleep(BACKOFF * attempt)
                    continue
                elif 500 <= response.status_code < 600:
                    # Server error; retry
                    logger.warning(f"Server error occurred: {response.status_code}. Retrying in {BACKOFF * attempt} seconds...")
                    time.sleep(BACKOFF * attempt)
                    continue
                else:
                    logger.error(f"HTTP error occurred: {error}")
                    raise error("Something went wrong")  # re-raise other HTTP errors
            except ValueError:
                logger.error(f"Invalid JSON response from {url}")
            else:
                raise RuntimeError(f"Request failed with status code {response.status_code}: {url}")
            
            if attempt < RETRIES:
                time.sleep(BACKOFF * attempt)

        raise RuntimeError(f"Request failed after {RETRIES} attempts: {url}")

    def getPage(self, offset=0, limit=20):
        return self._get(f"{BASE_URL}/pokemon",
                         params={"offset": offset, "limit": limit})

    def getList(self):
        """Every Pokemon name/url, for searching."""
        if not self.pokemon_list:
            response = self._get(f"{BASE_URL}/pokemon", params={"limit": 100000}).json()
            self.pokemon_list = [(pokemon["name"], pokemon["id"]) for pokemon in response["results"]]
        return self.pokemon_list

    def getPokemon(self, name):
        return self._get(f"{BASE_URL}/pokemon/{str(name).lower()}")