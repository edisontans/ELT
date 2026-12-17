# basic libaries
import requests
import time
import json
import sys

import os
from dotenv import load_dotenv
load_dotenv()

# my contact in a hidden file
contact = os.getenv("MUSICBRAINZ_CONTACT") 

# starting api
url = "https://musicbrainz.org/ws/2/artist"

# info im giving to the api
headers = {
    "User-Agent": f"ELT_Project/1.0.0 ({contact})"
}

limit = 100 # how much we want per call
offset = 0 # updater

# basic params
params = {
    "query": "LCD Soundsystem",
    "fmt": "json"
    # limit?
    # offset?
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

with open("artists.json", "w") as file:
    json.dump(data, file, indent=4)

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

with open("release-groups.json", "w") as file:
    json.dump(data, file, indent=4)

release_groups = data.get("release-groups", [])
albums_id = []

for release_group in release_groups:
    if (len(release_group.get("secondary-types")) == 0):
     print(release_group.get("title"))
     albums_id.append(release_group.get("id"))

print(albums_id)


