import requests
import logging
from time import sleep

logger = logging.getLogger(__name__)

class PokeClient():
    url = "https://pokeapi.co/api/v2/pokemon"
    def __init__(self,timeout = 10):
        self.session = requests.Session()
        self.timeout = timeout
    def get_page(self,limit,offset):
        for attempt in range(3):
            try:
                r = self.session.get(self.url, params = {"limit":limit,"offset":offset}, timeout = self.timeout)
                r.raise_for_status()
                logger.info("Success: %s",r.status_code)
                return r.json()
            except requests.exceptions.ConnectionError:
                logger.warning("Connection Error")
                sleep(2**attempt)
            except requests.exceptions.Timeout:
                logger.warning("Request Timed Out")
                sleep(2**attempt)
            except requests.exceptions.HTTPError as e:
                status = e.r.status_code
                if (status == 429 or status >= 500):
                    logger.warning("%s error, Retrying...",status)
                    sleep(2**attempt)
                else:
                    logger.error("Failed: status = %s, body = %s",status, "Client-Side Error")
                    raise
            except ValueError:
                raise ValueError("Response was not proper JSON")
        raise
    def getPokemon(self, name):
        for attempt in range(3):
            try:
                r = self.session.get(f"{self.url}/{name}" ,timeout = self.timeout)
                r.raise_for_status()
                logger.info("Success: %s",r.status_code)
                return r.json()
            except requests.exceptions.ConnectionError:
                logger.warning("Connection Error")
                sleep(2**attempt)
            except requests.exceptions.Timeout:
                logger.warning("Request Timed Out")
                sleep(2**attempt)
            except requests.exceptions.HTTPError as e:
                status = e.r.status_code
                if (status == 429 or status >= 500):
                    logger.warning("%s error, Retrying...",status)
                else:
                    logger.error("Failed: status = %s, body = %s",status)
                    raise
            except ValueError:
                raise ValueError("Response was not proper JSON")
        raise
    def close(self):
        self.session.close()
    def __enter__(self):
        return self
    def __exit__(self, *exc):
        self.close()