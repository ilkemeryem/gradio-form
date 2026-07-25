# 📋 Gradio Form & CSV Yönetim Sistemi

Gradio ve Pandas kullanılarak geliştirilmiş, `form.csv` dosyasına dinamik kayıt ekleme, veri arama ve anlık istatistik görüntüleme imkanı sunan modern bir web arayüzü.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Gradio](https://img.shields.io/badge/Gradio-6.0-orange)
![Pandas](https://img.shields.io/badge/Pandas-2.0%2B-green)

---

## ✨ Özellikler

- **📝 Dinamik Form Kaydı:** Ad, Soyad, E-posta, Yaş, Cinsiyet, Bölüm ve İş Durumu bilgilerini alır ve `form.csv` dosyasına kaydeder.
- **⚡ Anında & Yüksek Performans:** Özel HTML/CSS tablo motoru ile sıfır gecikmeli (0ms) sekme geçişi ve canlı veri gösterimi.
- **🔍 Canlı Arama & Filtreleme:** Kayıtlı veriler arasında isim, e-posta veya bölüme göre hızlı arama.
- **📊 Özet İstatistikler:** Toplam kayıt sayısı, ortalama yaş ve en çok tercih edilen bölüm verilerini anlık hesaplar.
- **🌐 Global Erişim:** Local, LAN ve `share=True` ile dünya genelinde erişilebilir bağlantı desteği.

---

## 🛠️ Kurulum

 projenizi bilgisayarınıza indirin ve gereksinimleri yükleyin:

```bash
git clone https://github.com/KULLANICI_ADI/gradio-form.git
cd gradio-form
pip install -r requirements.txt
```

---

## 🚀 Çalıştırma

Uygulamayı başlatmak için:

```bash
python app.py
```

Uygulama çalıştıktan sonra tarayıcınızda açılacak adres:
👉 `http://127.0.0.1:7860`

---

## 📁 Proje Yapısı

```
gradio-form/
├── app.py           # Gradio arayüz ve uygulama mantığı
├── form.csv         # Verilerin kaydedildiği CSV dosyası
├── requirements.txt # Gerekli Python kütüphaneleri
└── README.md        # Proje dokümantasyonu
```

---

## 📜 Lisans

MIT License © 2026
