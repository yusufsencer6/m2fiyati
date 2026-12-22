"""evler.csv dosyasını üretir. Veri örnek amaçlı üretilmiştir, gerçek ilan verisi değildir."""
import csv
import random

random.seed(7)
KONUM = {"merkez": 900_000, "gelisen": 350_000, "cevre": 0}

with open("evler.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["m2", "oda", "yas", "kat", "konum", "fiyat"])
    for _ in range(1200):
        m2 = random.randint(50, 250)
        oda = max(1, min(6, round(m2 / 40 + random.uniform(-0.7, 0.7))))
        yas = random.randint(0, 35)
        kat = random.randint(0, 15)
        konum = random.choice(list(KONUM))
        fiyat = (900_000 + m2 * 24_000 + oda * 120_000 - yas * 28_000
                 + kat * 15_000 + KONUM[konum] + random.gauss(0, 250_000))
        w.writerow([m2, oda, yas, kat, konum, round(fiyat, -3)])
