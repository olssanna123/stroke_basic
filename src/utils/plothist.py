
import sqlite3
import matplotlib.pyplot as plt

# Anslut till databasen
conn = sqlite3.connect("output/none10000.db")
cursor = conn.cursor()

cursor.execute("SELECT time FROM iterations")

# Konvertera sekunder till minuter
times = [row[0] / 60 for row in cursor.fetchall()]
print(f"Times (minuter): {times}")

# Stäng anslutningen
conn.close()

# Plotta histogram
plt.hist(times, bins=20, edgecolor="black")

plt.xlabel("Tid (minuter)")
plt.ylabel("Antal patienter")
plt.title(
    "Histogram över sparad tid för ett instrument med "
    "100% sensitivitet, N=1000, behandlingstid 30 min"
)
plt.grid(axis="y", alpha=0.3)

plt.show()
