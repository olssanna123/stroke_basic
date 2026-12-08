import sqlite3
import statistics
from scipy import stats
import math

# Anslut till databasen
conn = sqlite3.connect("output/test4sen90n1000.db")
cursor = conn.cursor()

cursor.execute("SELECT time FROM iterations")
times = [row[0] for row in cursor.fetchall() if row[0] != 0]

conn.close()

n = len(times)
print(f"Antal observationer efter filtrering: {n}")

if n < 2:
    raise ValueError("Det behövs minst två observationer.")

# Konvertera sekunder till HH:MM:SS
def sekunder_till_hhmmss(sekunder):
    sekunder = int(round(sekunder))
    timmar, rest = divmod(sekunder, 3600)
    minuter, sekunder = divmod(rest, 60)
    return f"{timmar:02d}:{minuter:02d}:{sekunder:02d}"

# Statistik beräknad i sekunder
medelvarde = statistics.mean(times)
median = statistics.median(times)
stickprovsvarians = statistics.variance(times)
stickprovsstandardavvikelse = statistics.stdev(times)

# 95 % konfidensintervall
t_kritiskt = stats.t.ppf(0.975, df=n - 1)
marginal = t_kritiskt * stickprovsstandardavvikelse / math.sqrt(n)

nedre_grans = medelvarde - marginal
ovre_grans = medelvarde + marginal

# Skriv ut resultaten
print(f"Stickprovsmedelvärde: {sekunder_till_hhmmss(medelvarde)}")
print(f"Median: {sekunder_till_hhmmss(median)}")
#print(f"Stickprovsvarians: {stickprovsvarians:.6f} sekunder²")
print(f"Stickprovsstandardavvikelse: {sekunder_till_hhmmss(stickprovsstandardavvikelse)}")
print(
    f"95 % konfidensintervall: "
    f"[{sekunder_till_hhmmss(nedre_grans)}, "
    f"{sekunder_till_hhmmss(ovre_grans)}]"
)
