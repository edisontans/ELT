# basic libaries
import requests
import time
import json
import sys

import os
from dotenv import load_dotenv
load_dotenv()

contact = os.getenv("MUSICBRAINZ_CONTACT")

url = "https://musicbrainz.org/ws/2/artist"

# info im giving to the api
headers = {
    "User-Agent": f"ELT_Project/1.0.0 ({contact})"
}

limit = 100 # how much we want per call
offset = 0 # updater

# basic params
params = {
    "query": "Radiohead",
    "fmt": "json"
}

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
        
data = response.json()

artists = data.get("artists", [])

artist_id = artists[0].get("id")

if len(artists) == 0:
    sys.exit("No Artist Found")
else:
    print("Artist Found!")

url = "https://musicbrainz.org/ws/2/release-group"

params = {
    "artist": artist_id,
    "fmt": "json",
    "type": "album"
}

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

data = response.json()

with open("artists.json", "w") as file:
    json.dump(data, file, indent=4)

release_groups = data.get("release-groups", [])

for release_group in release_groups:
    print(release_group.get("title"))