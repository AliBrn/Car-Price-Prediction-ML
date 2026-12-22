# 🚗 İkinci El Araç Fiyat Tahmini

![Uygulama ekran görüntüsü](Resim.png)

İkinci el araçların özelliklerinden satış fiyatını tahmin eden bir makine öğrenmesi projesidir. Random Forest modeli, Streamlit arayüzüyle kullanılabilir.

## 📌 Neler Yaptık

- Birebir aynı olan kayıtları sildik.
- `23.4 kmpl`, `1248 CC`, `74 bhp` gibi metin değerleri sayıya dönüştürdük.
- Kategorik verileri One-Hot Encoding ile dönüştürdük.
- Linear Regression, Lasso Regression ve Random Forest modellerini karşılaştırdık.
- En başarılı modeli Streamlit uygulamasına bağladık.

## 📊 Sonuç

| Model | Test R² | Ortalama hata (₹) | Eksi fiyat tahmini |
|---|---|---|---|
| Linear Regression | 0.66 | 165.406 | 85 |
| Lasso Regression | 0.66 | 165.406 | 85 |
| **Random Forest** | **0.91** | **77.399** | **0** |

Doğrusal modeller pahalı araçları olduğundan ucuz, bazı ucuz araçları eksi fiyatla tahmin etti. Random Forest bu sorunu çözdü.

Uygulamadaki Random Forest modeli araç markasını da kullanır. 5 katlı çapraz doğrulamada ortalama R² 0.89, ortalama hata yaklaşık 79.000 rupidir.

## 🚀 Nasıl Çalıştırılır?

```bash
git clone https://github.com/AliBrn/car-price-prediction-ml-.git
cd car-price-prediction-ml-
pip install -r Cars/requirements.txt
streamlit run Cars/app.py
```

Model ilk açılışta otomatik eğitilir, bu birkaç saniye sürebilir.

## 📁 Dosyalar

- `Cars/app.py` — Streamlit arayüzü
- `Cars/model.py` — Veri hazırlama ve model
- `Cars/Car_Price_Prediction.ipynb` — Analiz ve model karşılaştırması
- `Cars/Cardetails.csv` — Veri seti
- `Cars/requirements.txt` — Gerekli kütüphaneler

## 🗂️ Veri Seti

**Vehicle dataset** (Nehal Birla ve ark., `Car details v3.csv`) — [Kaggle](https://www.kaggle.com/datasets/nehalbirla/vehicle-dataset-from-cardekho)

Lisans: [Open Database, Database Contents](http://opendatacommons.org/licenses/dbcl/1.0/). Fiyatlar Hindistan pazarına aittir, Türkiye fiyatlarını yansıtmaz.
