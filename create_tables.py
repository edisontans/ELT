import psycopg

conn = psycopg.connect(dbname="music_elt")

curr = conn.cursor() 

with open("sql/create_tables.sql", "r") as file:
    sql = file.read()

curr.execute(sql)

conn.commit()
conn.close()