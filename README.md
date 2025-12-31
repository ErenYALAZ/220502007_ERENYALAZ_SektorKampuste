# 🐾 AI Support Image Classifier | Yapay Zeka Destekli Görüntü Sınıflandırıcı

![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.x-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)

Bu proje, derin öğrenme (Deep Learning) tekniklerini kullanarak 10 farklı hayvan türünü yüksek doğrulukla sınıflandırabilen uçtan uca bir yapay zeka uygulamasıdır. 

## 🎯 Proje Hedefi
Görsel verileri işleyip normalize ederek, eğitilmiş bir model aracılığıyla doğru sınıflandırmak ve bu süreci kullanıcı dostu, estetik bir web arayüzü ile sunmaktır.

## 🚀 Öne Çıkan Özellikler
- **Gelişmiş Mimari:** MobileNetV2 tabanlı Transfer Learning yaklaşımı.
- **Güçlü Veri İşleme:** Gerçek zamanlı Data Augmentation (Döndürme, Zoom, Kaydırma).
- **Profesyonel Arayüz:** Streamlit ile geliştirilmiş, Sidebar destekli, karanlık mod uyumlu UI.
- **Tahmin Geçmişi:** Yapılan analizlerin sistem oturumu boyunca saklanması.
- **Detaylı Raporlama:** En yüksek tahminin yanı sıra diğer olasılıkların dağılım grafiği.

## 📂 Desteklenen Hayvan Sınıfları
Modelimiz şu 10 farklı sınıfı tanıyabilmektedir:
- 🐶 Köpek | 🐴 At | 🐘 Fil | 🦋 Kelebek | 🐔 Tavuk
- 🐱 Kedi | 🐄 İnek | 🐑 Koyun | 🕷️ Örümcek | 🐿️ Sincap

## 🛠 Teknik Detaylar
- **Normalizasyon:** Görüntüler $[0, 1]$ aralığına normalize edilmiştir.
- **Boyutlandırma:** Girdi boyutu $224 \times 224 \times 3$ olarak belirlenmiştir.
- **Metrikler:** Accuracy, Precision ve Recall değerleri eğitim süresince optimize edilmektedir.
- **Optimizasyon:** Adam optimizer ($lr=0.0001$) ve Categorical Crossentropy kaybı kullanılmıştır.

## 💻 Kurulum ve Çalıştırma

### 1. Kütüphaneleri Yükleyin
```bash
pip install -r requirements.txt
```

### 2. Modeli Eğitin (Opsiyonel)
Model önceden eğitilmiştir ancak yeniden eğitmek isterseniz:
```bash
python train_model.py
```

### 3. Uygulamayı Başlatın
```bash
streamlit run app.py
```

## 📊 Örnek Kullanım Akışı
1. Sol panelden desteklenen hayvanları inceleyin.
2. Bir resim dosyası (.jpg, .png) yükleyin.
3. **Analiz Et** butonuna tıklayın.
4. Sağ panelde çıkan detaylı raporu inceleyin ve sol kısımdaki geçmişten takip edin.

---
*Bu çalışma, yapay zeka destekli görüntü işleme projeleri isterlerini (Görsel İşleme, Model Eğitimi, Arayüz Geliştirme, Dokümantasyon) tam kapsamlı olarak karşılamaktadır.*
