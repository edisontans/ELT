import json
import psycopg

from psycopg.types.json import Jsonb

conn = psycopg.connect(dbname="music_elt")

curr = conn.cursor()

with open("artists.json", "r") as file:
    artists_json_full = json.load(file)

with open("release-groups.json", "r") as file:
    release_groups_json_full = json.load(file)

artist_query = artists_json_full.get("artists")[0].get("name")
artist_id = artists_json_full.get("artists")[0].get("id")

with open("sql/load.sql", "r") as file:
    raw_artists_sql = file.readline()
    raw_release_groups_sql = file.readline()

curr.execute(raw_artists_sql, (artist_query, Jsonb(artists_json_full)))
curr.execute(raw_release_groups_sql, (artist_id, Jsonb(release_groups_json_full)))

conn.commit()
conn.close()
