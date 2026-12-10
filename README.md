# Antalya kar durumu

Antalya yaylaları ve Isparta (Keçiborlu, Gülköy) için rakıma göre düzeltilmiş kar tahmini ve **kar sürüşü için günlük gidiş puanı** (offroad).

- 8 model: ECMWF 9 km, ICON, GFS, Météo-France, UK Met Office, GEM, JMA (Open-Meteo) + Meteoblue
- 122 senaryoluk ensemble (ECMWF, GFS, ICON) ile gerçek kar ihtimali ve %10–%90 aralığı
- Son 7 günün yağışından yerdeki kar tahmini (birikim + erime)
- Gidiş puanı (0–10): yerde kar + gündüz kar yağışı artırır; tipi, sulu kar, sis, yolu kapatacak kar düşürür

Bölgeler (her biri alçak / orta / yüksek 3 noktada):

| Bölge | İlçe | Noktalar |
|---|---|---|
| Feslikan Yaylası | Konyaaltı | 1610 / 1870 / 2200 m |
| Karçukur Yaylası | Konyaaltı | 1860 / 2000 / 2270 m |
| Saklıkent Kayak Merkezi | Konyaaltı | 1630 / 1860 / 2440 m |
| Yarbaşçandır | Konyaaltı | 900 / 1300 / 1790 m |
| Hisarçandır | Konyaaltı | 890 / 1220 / 1430 m |
| Üçoluk Yaylası | Konyaaltı | 1250 / 1520 / 1570 m |
| Söğüt Cuması Yaylası | Kumluca | 1220 / 1400 / 1590 m |
| Keçiborlu (Isparta) | Keçiborlu | 960 / 1000 / 1300 m |
| Gülköy (Isparta) | Keçiborlu | 1320 / 1450 / 1665 m |

Bölge eklemek için `index.html` içindeki `REGIONS` listesine yeni bir kayıt eklemek yeterli. Her bölgeye doğrudan link: `#saklikent`, `#ucoluk` vb.

Veri: [Open-Meteo](https://open-meteo.com) (anahtarsız, tarayıcıdan) ve [Meteoblue](https://www.meteoblue.com) (`.github/workflows/meteoblue.yml` 3 saatte bir `scripts/meteoblue.py` ile `data/meteoblue.json` dosyasına yazar; anahtar `MB_KEY` secret'ında durur, repoda yoktur).

Canlı: https://07kagan07.github.io/Antalya-kar-durum/
