# Satış Primi ve Motivasyon Sistemi

Satış danışmanlarının aylık hedeflerini, net satışlarını ve kazandıkları primleri
takip etmek için geliştirilen bir proje.

<img width="1170" height="801" alt="WhatsApp Image 2026-12-02 at 20 20 47" src="https://github.com/user-attachments/assets/86590589-ab4a-43f1-8344-636c773908c1" />

## Kurulum ve çalıştırma

1. Python 3.12 veya daha yeni bir Python sürümüyle bir sanal ortam oluşturun:
   `python -m venv .venv`
2. Linux ve macOS'ta `source .venv/bin/activate` ile, Windows PowerShell'de
   `.venv\Scripts\Activate.ps1` ile ortamı etkinleştirin.
3. Flask'ı kurun: `python -m pip install -r requirements.txt`
4. Sunucuyu çalıştırın: `python -m flask --app app run`
5. Tarayıcıda `http://127.0.0.1:5000/` adresini açın.

## Prim kuralları

Kurallar `calculator.py` dosyasının başındaki tabloda durur.

- Net satış = toplam satış − iade ve iptaller
- Hedef gerçekleştirme (%) = net satış / hedef × 100
- Komisyon oranı: %100 ve üzeri için %2, %90–%100 arası için %1, %90 altı için %0
- Prim = net satış × komisyon oranı
- Ek prim = hedefi aşan tutarın %2,5'i
- Toplam prim = prim + ek prim

Kayıtlar proje klasöründeki `records.json` dosyasında saklanır.

## API sözleşmesi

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

