<div align="center">
  <img src="https://img.shields.io/badge/YAPAY_ZEKA-DER%C4%B0N_L%C3%96GRENME-red?style=for-the-badge" alt="AI" />
  <img src="https://img.shields.io/badge/DURUM-TAMAMLANDI-success?style=for-the-badge" alt="Status" />
  
  <br>
  <h1>🐾 Yapay Zeka Destekli Akıllı Görüntü Sınıflandırma Sistemi</h1>
  <p><strong>Bilgisayarlı Görü (Computer Vision) dünyasına profesyonel bir adım! Derin öğrenme algoritmaları ile eğitilmiş, yüksek hassasiyetli görüntü tanıma platformu.</strong></p>

  <img src="https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/TensorFlow-2.x-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white" alt="TensorFlow" />
  <img src="https://img.shields.io/badge/Keras-Latest-D00000?style=for-the-badge&logo=keras&logoColor=white" alt="Keras" />
  <img src="https://img.shields.io/badge/Streamlit-1.x-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit" />
  <img src="https://img.shields.io/badge/Numpy-Data-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="Numpy" />
</div>

<br>

---

## 📖 Proje Vizyonu ve Amacı

Bu çalışma, sıradan bir kod projesinden öte, **Yapay Zeka** ve **Derin Öğrenme** prensiplerinin gerçek dünya problemlerine nasıl uyarlanabileceğini kanıtlayan kapsamlı bir sistemdir. Akademik bir disiplinle hazırlanan bu platform; dijital görüntüleri piksellerinden analiz ederek, içerisinde yer alan objeleri (bu projede hayvan sınıfları üzerine odaklanılmıştır) milisaniyeler içinde teşhis edebilme yeteneğine sahiptir. 🚀

Sistem, insan gözünün ayırt edici özelliklerini taklit eden **Evrişimli Sinir Ağları (CNN)** mimarisi üzerine inşa edilmiştir.

---

## ✨ Sistemin Öne Çıkan Üstün Özellikleri

### 🧠 1. Gelişmiş Derin Öğrenme Mimarisi (CNN)
Sıradan algoritmaların aksine, bu sistem görüntüyü bir bütün olarak değil, katman katman analiz eder:
- **Öznitelik Çıkarımı (Feature Extraction):** Kenarlar, renkler, dokular ve karmaşık desenler Yapay Zeka tarafından otomatik olarak öğrenilir. 🧩
- **Yüksek Doğruluk Oranı:** Binlerce görüntü ile yapılan eğitim aşaması sayesinde, karmaşık arka planlarda bile nesneyi başarıyla ayırt eder. 📈

### 🌐 2. İnteraktif ve Modern Web Arayüzü (Streamlit)
Yapay zekanın karmaşık yapısını son kullanıcıya en basit ve şık haliyle sunan bir panel:
- **Sürükle-Bırak Teknolojisi:** Bilgisayarınızdan herhangi bir resmi kolayca yükleyin. 🖱️
- **Anlık Analiz:** Resim yüklendiği anda model arka planda çalışmaya başlar ve saniyeler içinde sonucu üretir. ⚡
- **Olasılık Skorları:** Yapay zekanın sonucundan ne kadar emin olduğunu gösteren "Güven Skoru" (Confidence Score) gösterimi. 🎯

### 🛡️ 3. Robust Veri İşleme Hattı (Pipeline)
Verinin ham halinden tahmin aşamasına kadar geçen profesyonel süreç:
- **Normalizasyon:** Görüntü piksellerinin yapay zekanın anlayacağı dile çevrilmesi (0-1 arası ölçeklendirme). 🔢
- **Resizing:** Farklı boyutlardaki her türlü görüntüyü modelin standartlarına (örn: 224x224) getiren akıllı ölçekleme. 🖼️

---

## 🛠️ Teknik Teknoloji Yığını (Tech Stack)

Bu proje, sektör standartlarındaki en güçlü kütüphaneler ile donatılmıştır:

- **Python 3.9+:** Projenin ana beyni, yüksek hızlı veri işleme. 🐍
- **TensorFlow & Keras:** Derin öğrenme modelinin katman katman inşası ve eğitimi için kullanılan endüstri standardı engine. 🔥
- **Streamlit:** Python kodunu profesyonel bir web uygulamasına dönüştüren modern framework. 💻
- **NumPy:** Matris tabanlı matematiksel hesaplamalar ve görüntü verisi manipülasyonu. 🧮
- **PIL (Pillow):** Görüntülerin açılması, işlenmesi ve filtreleme işlemleri için kullanılan temel kütüphane. 📷

---

## 🗂️ Proje Dosya Yapısı ve İçerik

| Dosya / Klasör | Açıklama |
| :--- | :--- |
| 📂 **Data/** | Modelin eğitimi için kullanılan devasa görüntü veri seti (Dataset). |
| 📄 **app.py** | Sistemin kalbi olan web arayüzü ve tahmin motorunun çalıştığı ana dosya. |
| 📄 **train_model.py** | Yapay zekanın "öğrenme" sürecini gerçekleştiren, CNN katmanlarının tanımlandığı eğitim scripti. |
| 🧠 **animal_model.h5** | Eğitilmiş, zekası dondurulmuş ve kullanıma hazır final yapay zeka modeli. |
| 📄 **requirements.txt** | Sistemin çalışması için gerekli olan tüm kütüphanelerin listesi. |

---

## 🚀 Nasıl Çalıştırılır?

Projeyi kendi bilgisayarınızda test etmek için aşağıdaki adımları izleyebilirsiniz:

1. **Gerekli Kütüphaneleri Yükleyin:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Web Uygulamasını Başlatın:**
   ```bash
   streamlit run app.py
   ```

3. **Kullanın:** Açılan tarayıcı ekranına bir resim yükleyin ve yapay zekanın gücüne tanık olun! 🌟

---

## 🦁 Sınıflandırılan Hayvanlar ve İkonlar
Modelimiz şu an için şu canlıları yüksek doğrulukla tanıyabilmektedir:
- 🐕 **Köpek (Dog)**
- 🐈 **Kedi (Cat)**
- 🐼 **Panda**
- 🐎 **At (Horse)**
- 🐘 **Fil (Elephant)**
- ...ve daha fazlası!

---

<div align="center">
  <p><strong>Bu proje, geleceğin teknolojisi olan Yapay Zeka'nın sınırsız gücünü temsil etmektedir.</strong></p>
  <sub>Geliştirici: <a href="https://github.com/ErenYALAZ">ErenYALAZ</a> | © 2024</sub>
</div>
