import requests
import logging
from time import sleep

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def get_pokemon_data(url,params,headers):
    for attempt in range(3):
        try:
            response = requests.get(url,params=params,headers=headers,timeout = 10)
            response.raise_for_status
            logger.info("Success: %s",response.status_code)
            return response.json()
        except requests.exceptions.ConnectionError:
            logger.warning("Connection Error",response.status_code)
            sleep(2**attempt)
        except requests.exceptions.Timeout:
            logger.warning("Request Timed Out",response.status_code)
            sleep(2**attempt)
        except requests.exceptions.HTTPError as e:
            status = e.response.status_code
            if (status == 429 or status >= 500):
                logger.warning("%s error, Retrying...",status)
            else:
                logger.error("Failed: status = %s, body = %s",status)
                raise
        except ValueError:
            raise ValueError("Response was not proper JSON")