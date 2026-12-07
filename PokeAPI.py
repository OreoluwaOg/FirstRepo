import requests
import logging
from time import sleep
from math import ceil

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
url = "https://pokeapi.co/api/v2/pokemon"

#Calls API and returns the data in JSON format. 
#If the request fails, it will retry up to 3 times with exponential backoff.
def get_pokemon_data(url,params=None,headers=None):
    for attempt in range(3):
        try:
            r = requests.get(url,params=params,headers=headers,timeout = 10)
            r.raise_for_status()
            count = r.json()["count"]
            r = requests.get(url,params = {"limit":count},headers=headers,timeout = 10)
            r.raise_for_status()
            logger.info("Success: %s",r.status_code)
            return r.json()["results"]
        #Checks for Connection Error
        except requests.exceptions.ConnectionError:
            logger.warning("Connection Error",response.status_code)
            sleep(2**attempt)
        #Checks for Timeout Error
        except requests.exceptions.Timeout:
            logger.warning("Request Timed Out",response.status_code)
            sleep(2**attempt)
        #Checks for HTTP Error. 
        #If the error is 429 or >= 500, it will retry. Otherwise, it will raise the error.
        except requests.exceptions.HTTPError as e:
            status = e.response.status_code
            if (status == 429 or status >= 500):
                logger.warning("%s error, Retrying...",status)
            else:
                logger.error("Failed: status = %s, body = %s",status)
                raise
        #Checks for JSON Decode Error
        except ValueError:
            raise ValueError("Response was not proper JSON")

#Gets the Specific Page the User requested.
def get_page(page_no , response , page_length, max_pages):
    start = (page_no-1) * page_length
    stop = start + page_length
    page_content = []
    if (stop > len(response)):
        stop = len(response)
    if (page_no <= max_pages):
        for i in range(start,stop):
            page_content.append(response[i])
        page = (page_no , page_content)
        return page   
    else:
        return"More than total pages"
#Displays the data for the user
def display_Data(data):
    print(data)
#Lets the User Request Data
def request_Data(response):
    while True:
        try:
            page_length = int(input("Enter the number of entries per page(Should be less than 50): "))
            if(page_length <= 0 or page_length >50):
                raise
            break
        except ValueError:
            print("Strings are not allowed")
        except:
            print("Invalid Input")
    max_pages = ceil(len(response)/page_length)
    default = 1
    active = True
    while (active == True):
        while (active == True):
            try:
                userInput = (input(f"Enter the page number out (Max is {max_pages},0 to quit): "))
                if (userInput == ""):
                    page_no = default
                elif(userInput == "0"):
                    active = False
                    break
                else:
                    page_no = int(userInput)
                if(page_no <= -1 or page_no > max_pages):
                    raise
                break
            except ValueError:
                print("Strings are not allowed")
            except:
                print("Invalid Input")
        if (active == True):
            data = get_page(page_no,response,page_length,max_pages)
            display_Data(data)
            default = page_no + 1
response = get_pokemon_data(url)
request_Data(response)