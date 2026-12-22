import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

SAYILAR = ["m2", "oda", "yas", "kat"]
SUTUNLAR = SAYILAR + ["merkez", "gelisen"]


def hazirla(df):
    df = df.copy()
    df["merkez"] = (df["konum"] == "merkez").astype(int)
    df["gelisen"] = (df["konum"] == "gelisen").astype(int)
    return df[SUTUNLAR]


veri = pd.read_csv("evler.csv")
X = hazirla(veri)
X_train, X_test, y_train, y_test = train_test_split(X, veri["fiyat"], test_size=0.2, random_state=1)
model = LinearRegression().fit(X_train, y_train)
r2 = r2_score(y_test, model.predict(X_test))
hata_payi = mean_absolute_error(y_test, model.predict(X_test))
ortalama = X_train.mean()


def tahmin_et(ev):
    """Tahmini fiyatı ve ortalama eve göre her özelliğin etkisini döndürür."""
    x = hazirla(pd.DataFrame([ev])).iloc[0]
    katki = dict(zip(SUTUNLAR, model.coef_ * (x - ortalama).to_numpy()))
    baz = model.intercept_ + float(model.coef_ @ ortalama.to_numpy())
    kalemler = [
        ("Ortalama ev", baz),
        ("Büyüklük", katki["m2"]),
        ("Oda sayısı", katki["oda"]),
        ("Bina yaşı", katki["yas"]),
        ("Kat", katki["kat"]),
        ("Konum", katki["merkez"] + katki["gelisen"]),
    ]
    return sum(t for _, t in kalemler), kalemler
