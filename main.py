import sqlite3

conn = sqlite3.connect("movie.db")
cur = conn.cursor()

movies = cur.execute("SELECT * FROM movies").fetchall()
conn.execute("SELECT * FROM movies")

def find_all(a: list, b: str, start=0):
    for item in a:
        if isinstance(item, (tuple, list, set)):
            start = find_all(item, b, start)

        elif isinstance(item, str):
            finded = item.find(b)
            start += max(0, finded)

    return start

word = input("Bir kelime girin: ")

print(f"Bu verilerde {find_all(movies, word)} defa '{word}' geçmiş!")

cur.close()
conn.close()
