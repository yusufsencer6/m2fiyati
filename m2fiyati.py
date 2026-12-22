import os

from flask import Flask, render_template, request

from tahminci import hata_payi, r2, tahmin_et

app = Flask(__name__)
SINIR = {"m2": (50, 250), "oda": (1, 6), "yas": (0, 35), "kat": (0, 15)}
KONUMLAR = {"merkez": "Şehir merkezi", "gelisen": "Gelişen bölge", "cevre": "Şehir dışı"}


@app.template_filter("tl")
def tl(sayi):
    return f"{round(sayi, -3):,.0f}".replace(",", ".")


@app.route("/", methods=["GET", "POST"])
def ana_sayfa():
    form = {"m2": 120, "oda": 3, "yas": 5, "kat": 2, "konum": "merkez"}
    sonuc = hata = None
    if request.method == "POST":
        form = request.form.to_dict()
        try:
            ev = {ad: int(form[ad]) for ad in SINIR}
            if any(not alt <= ev[ad] <= ust for ad, (alt, ust) in SINIR.items()):
                raise ValueError
            if form["konum"] not in KONUMLAR:
                raise ValueError
            ev["konum"] = form["konum"]
            fiyat, kalemler = tahmin_et(ev)
            sonuc = {"fiyat": fiyat, "kalemler": kalemler, "m2_fiyat": fiyat / ev["m2"],
                     "alt": fiyat - hata_payi, "ust": fiyat + hata_payi}
        except (KeyError, ValueError):
            hata = "Lütfen değerleri kontrol edin."
    return render_template("fis.html", form=form, sinir=SINIR, konumlar=KONUMLAR,
                           sonuc=sonuc, hata=hata, r2=r2)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
