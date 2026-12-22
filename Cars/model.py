"""Car Price Prediction: veri hazırlama ve Random Forest modeli."""
from pathlib import Path

import pandas as pd
from sklearn.compose import make_column_transformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder

VERI_YOLU = Path(__file__).resolve().parent / "Cardetails.csv"  # Bu dosyanın yanındaki veri seti
KATEGORIK = ["brand", "fuel", "seller_type", "transmission", "owner"]
SAYISAL = ["year", "km_driven", "mileage", "engine", "max_power"]


def veri_hazirla(yol=VERI_YOLU):
    df = pd.read_csv(yol)
    df["brand"] = df["name"].str.split().str[0]  # "Maruti Swift Dzire VDI" -> "Maruti"
    df["brand"] = df["brand"].replace({"Land": "Land Rover", "Ashok": "Ashok Leyland"})
    for sutun in ["mileage", "engine", "max_power"]:  # "23.4 kmpl" -> 23.4
        df[sutun] = pd.to_numeric(df[sutun].str.split().str[0], errors="coerce")
        df.loc[df[sutun] == 0, sutun] = None  # 0 değeri gerçekte eksik veridir
    df = df[KATEGORIK + SAYISAL + ["selling_price"]]
    return df.dropna().drop_duplicates().reset_index(drop=True)


def model_olustur():
    # Marka, yakıt gibi kategoriler One-Hot Encoding ile dönüştürülür, sıralama anlamı taşımaz
    donusum = make_column_transformer(
        (OneHotEncoder(handle_unknown="ignore"), KATEGORIK), remainder="passthrough"
    )
    return make_pipeline(
        donusum, RandomForestRegressor(n_estimators=200, min_samples_leaf=2, random_state=42, n_jobs=-1)
    )


def model_egit(df):
    return model_olustur().fit(df[KATEGORIK + SAYISAL], df["selling_price"])
