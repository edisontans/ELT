# basic libaries
import requests
import time
import json
import sys

import os
from dotenv import load_dotenv
load_dotenv()

from extract_helper import api_call

contact = os.getenv("MUSICBRAINZ_CONTACT") # my contact in a hidden file

url = "https://musicbrainz.org/ws/2/artist" # starting api url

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

# helper function i made for API call
data = api_call(url, headers, params).json()

# dumps json file
with open("artists.json", "w") as file:
    json.dump(data, file, indent=4)


artists = data.get("artists", [])
print(artists[0].keys())
if len(artists) == 0:
    sys.exit("No Artist Found")
else:
    print("Artist Found!")
artist_id = artists[0].get("id")


url = "https://musicbrainz.org/ws/2/release-group"

# redefinition of params for 2nd api call
params = {
    "artist": artist_id,
    "fmt": "json"
}

data = api_call(url, headers, params).json()

with open("release-groups.json", "w") as file:
    json.dump(data, file, indent=4)

release_groups = data.get("release-groups", [])


albums_ids = []

for release_group in release_groups:
    if (len(release_group.get("secondary-types")) == 0 and release_group.get("primary-type") == "Album"):
     print(release_group.get("title"))
     albums_ids.append(release_group.get("id"))

print(albums_ids)

# for albums_id in albums_ids:

