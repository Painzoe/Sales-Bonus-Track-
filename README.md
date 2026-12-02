# Satış Primi ve Motivasyon Sistemi

Satış danışmanlarının aylık hedeflerini, net satışlarını ve kazandıkları primleri
takip etmek için geliştirilen bir üniversite projesi.

## Kurulum ve çalıştırma

1. Python 3.12 veya daha yeni bir Python sürümüyle bir sanal ortam oluşturun:
   `python -m venv .venv`
2. Linux ve macOS'ta `source .venv/bin/activate` ile, Windows PowerShell'de
   `.venv\Scripts\Activate.ps1` ile ortamı etkinleştirin.
3. Flask'ı kurun: `python -m pip install -r requirements.txt`
4. Sunucuyu çalıştırın: `python -m flask --app app run`
5. Tarayıcıda `http://127.0.0.1:5000/` adresini açın.

## Planlanan API sözleşmesi

- `GET /` ana sayfayı gösterir.
- `POST /api/calculate` hesaplama sonucunu `200` ile döndürür.
- `POST /api/records` girdilerden sonucu yeniden hesaplar ve kaydı `201` ile döndürür.
- `GET /api/records` kayıt dizisini `200` ile döndürür. Boş geçmiş `[]` ile gösterilir.

Her iki POST isteği JSON nesnesi alır.

```json
{"name":"Ahmet","month":"2026-12","target":500000,"total_sales":650000,"returns":25000}
```

Örnek hesaplama sonucu:

```json
{
  "net_sales": 625000,
  "achievement": 125,
  "commission_rate": 0.02,
  "bonus": 12500,
  "extra_bonus": 3125,
  "total_bonus": 15625,
  "motivation": "Harika performans! Hedefinin üzerine çıktın."
}
```

Kayıt nesnesi, doğrulanmış beş giriş alanı ile hesaplama sonucu alanlarını içerir.
Aynı ayda ad karşılaştırılırken baştaki ve sondaki boşluklar ve harf büyüklüğü
yok sayılır. Hata gövdesi `{"error":"Türkçe hata mesajı"}` biçimindedir.
Geçersiz giriş veya bozuk JSON için `400`, JSON olmayan içerik türü için
`415`, mükerrer kayıt için `409`, saklama hatası için `500` kullanılır.
