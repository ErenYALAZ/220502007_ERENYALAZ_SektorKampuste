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


---

<div align="center">
  <img src="https://img.shields.io/badge/AI-DEEP_LEARNING-red?style=for-the-badge" alt="AI" />
  <img src="https://img.shields.io/badge/STATUS-COMPLETE-success?style=for-the-badge" alt="Status" />
  
  <br>
  <h1>🐾 AI-Powered Intelligent Image Classification System</h1>
  <p><strong>A professional leap into the world of Computer Vision! A high-precision image recognition platform trained with state-of-the-art deep learning algorithms.</strong></p>

  <img src="https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/TensorFlow-2.x-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white" alt="TensorFlow" />
  <img src="https://img.shields.io/badge/Keras-Latest-D00000?style=for-the-badge&logo=keras&logoColor=white" alt="Keras" />
  <img src="https://img.shields.io/badge/Streamlit-1.x-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit" />
  <img src="https://img.shields.io/badge/Numpy-Data-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="Numpy" />
</div>

<br>

---

## 📖 Project Vision & Purpose

This project is more than just a code repository; it is a comprehensive system proving how **Artificial Intelligence** and **Deep Learning** principles can be adapted to real-world problems. Developed with academic discipline, this platform has the capability to analyze digital images down to their pixels and identify the objects within them (specifically focused on animal classes in this project) within milliseconds. 🚀

The system is built on a **Convolutional Neural Network (CNN)** architecture that mimics the distinguishing features of the human eye.

---

## ✨ Outstanding Features of the System

### 🧠 1. Advanced Deep Learning Architecture (CNN)
Unlike ordinary algorithms, this system analyzes an image layer by layer:
- **Feature Extraction:** Edges, colors, textures, and complex patterns are automatically learned by the AI. 🧩
- **High Accuracy Rate:** Thanks to the training phase conducted with thousands of images, it successfully distinguishes objects even in complex backgrounds. 📈

### 🌐 2. Interactive & Modern Web Interface (Streamlit)
A panel that presents the complex structure of AI in its simplest and most elegant form to the end-user:
- **Drag-and-Drop Technology:** Easily upload any image from your computer. 🖱️
- **Instant Analysis:** The moment the image is uploaded, the model starts working in the background and produces results within seconds. ⚡
- **Probability Scores:** Display of a "Confidence Score" showing how sure the AI is of its result. 🎯

### 🛡️ 3. Robust Data Processing Pipeline
A professional process from raw data to the prediction phase:
- **Normalization:** Translating image pixels into the language of AI (scaling between 0-1). 🔢
- **Resizing:** Intelligent scaling that brings any image of any size to the model's standards (e.g., 224x224). 🖼️

---

## 🛠️ Technical Tech Stack

This project is equipped with the strongest industry-standard libraries:

- **Python 3.9+:** The main brain of the project, high-speed data processing. 🐍
- **TensorFlow & Keras:** The industry-standard engine used for building and training the deep learning model layer by layer. 🔥
- **Streamlit:** A modern framework that turns Python code into a professional web application. 💻
- **NumPy:** Matrix-based mathematical calculations and image data manipulation. 🧮
- **PIL (Pillow):** The fundamental library used for opening, processing, and filtering images. 📷

---

## 🗂️ Project File Structure & Content

| File / Folder | Description |
| :--- | :--- |
| 📂 **Data/** | Massive image dataset used for training the model. |
| 📄 **app.py** | The main file where the web interface and prediction engine, the heart of the system, run. |
| 📄 **train_model.py** | The training script where the "learning" process of the AI takes place and CNN layers are defined. |
| 🧠 **animal_model.h5** | Trained, frozen intelligence, and ready-to-use final AI model. |
| 📄 **requirements.txt** | List of all libraries required for the system to run. |

---

## 🚀 How to Run?

You can follow these steps to test the project on your own computer:

1. **Install Required Libraries:**
   `ash
   pip install -r requirements.txt
   `

2. **Start the Web Application:**
   `ash
   streamlit run app.py
   `

3. **Use it:** Upload a picture to the opened browser screen and witness the power of AI! 🌟

---

## 🦁 Classified Animals & Icons
Our model can currently recognize the following creatures with high accuracy:
- 🐕 **Dog**
- 🐈 **Cat**
- 🐼 **Panda**
- 🐎 **Horse**
- 🐘 **Elephant**
- ...and more!

---

<div align="center">
  <p><strong>This project represents the limitless power of Artificial Intelligence, the technology of the future.</strong></p>
  <sub>Developer: <a href="https://github.com/ErenYALAZ">ErenYALAZ</a> | © 2024</sub>
</div>