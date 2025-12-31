import streamlit as st
import tensorflow as tf
from PIL import Image, ImageOps
import numpy as np
import os
import pandas as pd
import datetime

# Sayfa Ayarları (Geniş düzen ve özel başlık)
st.set_page_config(
    page_title="Hayvan Sınıflandırıcı Pro", 
    page_icon="🐾", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CSS İle Özelleştirme ---
st.markdown("""
    <style>
    /* Ana Arka Plan */
    .main {
        background-color: #f5f5f5;
    }
    /* Başlık Stili */
    h1 {
        color: #2c3e50;
        text-align: center;
        font-family: 'Helvetica Neue', sans-serif;
    }
    /* Buton Stili */
    .stButton>button {
        color: white;
        background: linear-gradient(90deg, #4b6cb7 0%, #182848 100%);
        border: none;
        border-radius: 20px;
        height: 50px;
        width: 100%;
        font-size: 18px;
        transition: all 0.3s ease 0s;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0px 5px 15px rgba(0,0,0,0.2);
    }
    /* Kart Görünümü */
    .css-1r6slb0 {
        background-color: white;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    /* Sidebar */
    .css-1d391kg {
        background-color: #2c3e50;
    }
    </style>
    """, unsafe_allow_html=True)

# --- Başlık ve Giriş ---
col1, col2, col3 = st.columns([1,2,1])
with col2:
    st.title("🐾 AI Hayvan Dedektifi")
    st.markdown("<p style='text-align: center; color: gray;'>Yapay zeka destekli görüntü analiz sistemi.</p>", unsafe_allow_html=True)
    st.markdown("---")

# --- Etiket Çevirisi ve İkonlar ---
ANIMAL_DETAILS = {
    'cane': {'tr': 'Köpek', 'icon': '🐶'},
    'cavallo': {'tr': 'At', 'icon': '🐴'},
    'elefante': {'tr': 'Fil', 'icon': '🐘'},
    'farfalla': {'tr': 'Kelebek', 'icon': '🦋'},
    'gallina': {'tr': 'Tavuk', 'icon': '🐔'},
    'gatto': {'tr': 'Kedi', 'icon': '🐱'},
    'mucca': {'tr': 'İnek', 'icon': '🐄'},
    'pecora': {'tr': 'Koyun', 'icon': '🐑'},
    'ragno': {'tr': 'Örümcek', 'icon': '🕷️'},
    'scoiattolo': {'tr': 'Sincap', 'icon': '🐿️'}
}

# --- Sidebar: Hayvan Listesi ve Geçmiş ---
with st.sidebar:
    st.header("📚 Desteklenen Hayvanlar")
    st.info("Bu model aşağıdaki 10 sınıfı tanıyabilir:")
    
    # Listeyi şık bir şekilde göster
    for key, val in ANIMAL_DETAILS.items():
        st.markdown(f"**{val['icon']} {val['tr']}**")
    
    st.markdown("---")
    st.info("� Her analizden sonra yeni bir resim yükleyebilir veya mevcut resim üzerinde tekrar analiz yapabilirsiniz.")


def load_model():
    model_path = 'animal_model.h5'
    if not os.path.exists(model_path):
        return None
    return tf.keras.models.load_model(model_path)

def get_class_names():
    if os.path.exists('class_names.txt'):
        with open('class_names.txt', 'r') as f:
            class_names = [line.strip() for line in f.readlines()]
        return class_names
    return sorted(ANIMAL_DETAILS.keys())

model = load_model()
class_names = get_class_names()

# --- Ana Alan: Yükleme ve Sonuç ---
col_upload, col_result = st.columns(2)
analyze_pressed = False

with col_upload:
    st.subheader("📸 Resim Yükle")
    uploaded_file = st.file_uploader("Bir hayvan fotoğrafı seçin...", type=["jpg", "png", "jpeg"])
    
    if uploaded_file is not None:
        st.info("💡 **Not:** JPG dosyanızı yükleyin ardından aşağıdaki 'Analiz Et' tuşuna basın.")
        
        # Butonu resmin üstüne koyuyoruz
        if st.button("Analiz Et"):
             analyze_pressed = True
             
        st.markdown("---")
        image = Image.open(uploaded_file)
        st.image(image, caption='Yüklenen Resim', use_column_width=True)

with col_result:
    st.subheader("🔍 Analiz Raporu")
    
    if uploaded_file is None:
        st.info("Analiz için lütfen sol taraftan bir resim yükleyip, altındaki 'Analiz Et' butonuna basınız. 👈")
    elif analyze_pressed:
        if model is None:
            st.error("Model dosyası bulunamadı! Lütfen eğitimi tamamlayın.")
        else:
            with st.spinner('Pikseller taranıyor...'):
                # Resmi Hazırla
                # Pillow 10+ için uyumluluk
                if hasattr(Image, 'Resampling'):
                    resample_method = Image.Resampling.LANCZOS
                else:
                    resample_method = Image.ANTIALIAS
                    
                img = ImageOps.fit(image, (224, 224), resample_method)
                img_array = np.asarray(img)
                img_array = img_array / 255.0
                img_array = np.expand_dims(img_array, axis=0)
                
                # Tahmin
                prediction = model.predict(img_array)
                confidence = np.max(prediction)
                predicted_class_idx = np.argmax(prediction)
                predicted_class_name = class_names[predicted_class_idx]
                
                # Sonuç Detayları
                tr_name = ANIMAL_DETAILS.get(predicted_class_name, {}).get('tr', predicted_class_name)
                icon = ANIMAL_DETAILS.get(predicted_class_name, {}).get('icon', '❓')
                conf_score = confidence * 100
                
                # Sonucu Ekrana Bas
                st.success(f"Tespit Tamamlandı!")
                st.markdown(f"<h2 style='color: #4CAF50;'>{icon} {tr_name}</h2>", unsafe_allow_html=True)
                st.metric(label="Güven Oranı", value=f"%{conf_score:.2f}")
                st.progress(int(conf_score))
                
                # Sonuçlar başarıyla hesaplandı.
                
                # Diğer Olasılıklar (Accordion içinde)
                with st.expander("Detaylı Olasılık Dağılımı", expanded=True):
                    st.write("Modelin diğer tahminleri:")
                    
                    # Sort predictions for better visualization
                    pred_list = []
                    for i, prob in enumerate(prediction[0]):
                        cls = class_names[i]
                        pred_list.append((prob, cls))
                    
                    # Sort descending
                    pred_list.sort(key=lambda x: x[0], reverse=True)
                    
                    for prob, cls in pred_list:
                       t_cls = ANIMAL_DETAILS.get(cls, {}).get('tr', cls)
                       if prob > 0.01:
                           col_label, col_bar, col_val = st.columns([2,5,1])
                           with col_label: st.write(f"**{t_cls}**")
                           with col_bar: st.progress(int(prob*100))
                           with col_val: st.write(f"%{prob*100:.1f}")

# --- Footer ---
st.markdown("---")
st.markdown("<div style='text-align: center; color: gray;'>Developed with ❤️ using TensorFlow & Streamlit</div>", unsafe_allow_html=True)
