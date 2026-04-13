import psycopg2
from config import DB_PASSWORD
from flask import Flask, render_template

app = Flask(__name__)

def get_db_connection():
    conn = psycopg2.connect(
        host="localhost", 
        database = "Ankieta",
        user = "postgres",
        password = DB_PASSWORD
    )
    return conn

@app.route("/glosuj/<wybrany_sport>", methods=["POST"])
def glosuj(wybrany_sport):
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("UPDATE sporty SET liczba_glosow = liczba_glosow + 1 WHERE nazwa = %s;", (wybrany_sport,))

    conn.commit()

    cur.execute("SELECT liczba_glosow FROM sporty WHERE nazwa = %s;", (wybrany_sport,))
    nowy_wynik = cur.fetchone()[0]

    cur.close()
    conn.close()

    return str(nowy_wynik)

@app.route("/")
def home():

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("UPDATE sporty SET liczba_glosow = 0;")
    conn.commit()

    cur.execute("SELECT nazwa, liczba_glosow FROM sporty ORDER BY id;")

    dane_z_bazy = cur.fetchall()

    cur.close()
    conn.close()
    return render_template("index.html", wyniki=dane_z_bazy)

if __name__== "__main__":
    app.run(debug=True)