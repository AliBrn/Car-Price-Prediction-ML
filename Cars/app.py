import pandas as pd
import streamlit as st

from model import KATEGORIK, SAYISAL, model_egit, veri_hazirla

YAKIT = {"Diesel": "Dizel", "Petrol": "Benzin", "LPG": "LPG", "CNG": "CNG"}
SATICI = {"Individual": "Bireysel", "Dealer": "Galeri", "Trustmark Dealer": "Yetkili galeri"}
VITES = {"Manual": "Manuel", "Automatic": "Otomatik"}
SAHIP = {
    "First Owner": "1. sahip",
    "Second Owner": "2. sahip",
    "Third Owner": "3. sahip",
    "Fourth & Above Owner": "4. sahip ve üzeri",
    "Test Drive Car": "Test sürüş aracı",
}


# Model ilk açılışta bir kez eğitilir, sonra bellekten kullanılır
@st.cache_resource(show_spinner="Model hazırlanıyor...")
def hazirla():
    df = veri_hazirla()
    return df, model_egit(df)


st.set_page_config(page_title="Araç Fiyat Tahmini", page_icon="🚗")
st.title("🚗 İkinci El Araç Fiyat Tahmini")
st.caption("Hindistan ikinci el araç verisiyle eğitilmiş Random Forest modeli. Fiyatlar Hindistan rupisidir (₹).")

df, model = hazirla()

sol, sag = st.columns(2)
with sol:
    markalar = sorted(df["brand"].unique())
    marka = st.selectbox("Marka", markalar, index=markalar.index("Maruti"))
    yil = st.slider("Model yılı", int(df["year"].min()), int(df["year"].max()), 2015)
    km = st.number_input("Kilometre", 1_000, 500_000, 60_000, step=5_000)
    yakit = st.selectbox("Yakıt", list(YAKIT), format_func=YAKIT.get)
    vites = st.selectbox("Vites", list(VITES), format_func=VITES.get)
with sag:
    satici = st.selectbox("Satıcı", list(SATICI), format_func=SATICI.get)
    sahip = st.selectbox("Araç sahibi", list(SAHIP), format_func=SAHIP.get)
    tuketim = st.slider("Yakıt verimi (km/litre)", 9.0, 42.0, 20.0, 0.5)
    motor = st.slider("Motor hacmi (cc)", 600, 3600, 1250, 50)
    guc = st.slider("Motor gücü (bhp)", 30, 400, 80, 5)

if st.button("Fiyatı Tahmin Et", type="primary"):
    arac = pd.DataFrame(
        [[marka, yakit, satici, vites, sahip, yil, km, tuketim, motor, guc]], columns=KATEGORIK + SAYISAL
    )
    fiyat = model.predict(arac)[0]
    st.metric("Tahmini fiyat", "₹ " + f"{round(fiyat, -3):,.0f}".replace(",", "."))
    adet = int((df["brand"] == marka).sum())
    if adet < 20:
        st.warning(f"Veri setinde yalnızca {adet} adet {marka} var, bu tahmin daha az güvenilirdir.")
