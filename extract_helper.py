import time
import requests

def api_call (url, headers, params):
    # a counter for number of tries to api call + delay between those calls
    attempts = 0
    delay = 1

    while True: 
        try:
            time.sleep(delay)
            response = requests.get(
                url,
                headers=headers,
                params=params
            )
            response.raise_for_status()
            break

        except requests.RequestException as error:
            attempts += 1
            delay = 2 ** attempts
            print("HTTP Error! Retrying " + str(attempts) + "/3...")
            if (attempts == 3):
                raise

    return response


     