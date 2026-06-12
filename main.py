import streamlit as st
import random
import json
import os

# --- SAYFA AYARLARI ---
st.set_page_config(page_title="Roza", page_icon="🌹", layout="centered")

# --- KALICI HAFIZA SİSTEMİ ---
HAFIZA_DOSYASI = "roza_hafiza.json"

def hafizayi_yukle():
    if os.path.exists(HAFIZA_DOSYASI):
        with open(HAFIZA_DOSYASI, "r", encoding="utf-8") as f:
            return json.load(f)
    return {
        "dil_secimi": "Türkçe", 
        "hayvan": "Kedi 🐱", 
        "tema_rengi": "Canlı Kırmızı 🔴", 
        "gorunum_modu": "Aydınlık Mod ☀️",
        "sohbetler": []
    }

def hafizaya_kaydet(veri):
    with open(HAFIZA_DOSYASI, "w", encoding="utf-8") as f:
        json.dump(veri, f, ensure_ascii=False, indent=4)

if "roza_veri" not in st.session_state:
    st.session_state.ruza_veri = hafizayi_yukle()

# --- SOL MENÜ (İKİ ÇİZGİLİ AYAR PANELİ) ---
with st.sidebar:
    st.title("⚙️ Roza Ayarları")
    st.write("Uygulamanın dış tasarımını ve dilini buradan değiştirebilirsin:")
    
    # Görünüm ve Renk Özelleştirmeleri
    renk = st.selectbox("Tema Rengi Seçin:",
                        

