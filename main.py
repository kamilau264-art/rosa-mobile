import streamlit as st
import random
import json
import os
from datetime import datetime

# --- SAYFA VE DIKEY EKRAN AYARLARI ---
st.set_page_config(page_title="Rosa Mobile", page_icon="🌹", layout="centered")

# --- HAFIZA (VERİTABANI) SİSTEMİ ---
# Konuşmaları kalıcı olarak telefonun içinde saklamak için JSON dosyası kullanıyoruz
HAFIZA_DOSYASI = "rosa_hafiza.json"

def hafizayi_yukle():
    """Geçmişte konuşulan her şeyi dosyadan geri yükler"""
    if os.path.exists(HAFIZA_DOSYASI):
        with open(HAFIZA_DOSYASI, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def hafizaya_kaydet(sohbet_gecmisi):
    """Yeni konuşmaları unutmamak üzere dosyaya yazar"""
    with open(HAFIZA_DOSYASI, "w", encoding="utf-8") as f:
        json.dump(sohbet_gecmisi, f, ensure_ascii=False, indent=4)

# Uygulama başladığında eski hafızayı canlandır
if "sohbet_hafizasi" not in st.session_state:
    st.session_state.sohbet_hafizasi = hafizayi_yukle()

# --- ROSA KARAKTER TANIMI ---
st.title("🌹 ROSA: MOBİL ARKADAŞINIZ")
st.write("*(Asla Unutmayan Babaanne Ruhlu Yapay Zeka)*")

# --- 1. ADIM: DİL SEÇİMİ ---
st.subheader("🌐 Dil Seçiniz / Choose Language")
dil_secenekleri = {"Türkçe": "TR", "O'zbekcha": "UZ", "English": "EN", "Français": "FR"}
secilen_dil = st.selectbox("Uygulama Dili:", list(dil_secenekleri.keys()))

# --- 2. ADIM: EVCİL HAYVAN SEÇİMİ ---
st.subheader("🐾 Rosa'nın Yanına Bir Evcil Hayvan Seçin")
hayvan_secenekleri = {"🐱 Kedi": "kedi", "🐶 Köpek": "kopek", "🐼 Panda": "panda", "🦜 Kuş": "kus"}
secilen_hayvan = st.radio("Evcil Hayvanınız:", list(hayvan_secenekleri.keys()), horizontal=True)

babaanne_tarzi_cevaplar = [
    "Eee, anlat bakalım dertsiz tasasız genç! Nereye gidiyorsun tek başına, beni buralarda ağaç ettin!",
    "Sonunda gelebildin aklın bir karış havada! Neyse, hadi bakalım bugün ne yapıyoruz?",
    "Bak hele bak, üstüne kalın bir şeyler aldın mı dışarısı serindir! Neredesin şimdi, anlat bana."
]

st.markdown("---")

# --- Streamlit Durum Yönetimi ---
if "rosa_baslatildi" not in st.session_state:
    st.session_state.rosa_baslatildi = False

# --- 3. ADIM: KARŞILAMA VE SOHBET EKRANI ---
if st.button("Rosa'yı Başlat ✨", use_container_width=True):
    st.session_state.rosa_baslatildi = True
    st.success("Rosa başarıyla başlatıldı ve hafızası yüklendi!")

if st.session_state.rosa_baslatildi:
    st.info(f"**[{secilen_hayvan} ile Genç Rosa]:** {random.choice(babaanne_tarzi_cevaplar)}")

    # GEÇMİŞ HATIRLAMA EKRANI (Bir ay önce bile konuşulsa burada listelenir)
    st.subheader("📚 Rosa'nın Unutmadığı Geçmiş Konuşmalarınız")
    if st.session_state.sohbet_hafizasi:
        for sohbet in st.session_state.sohbet_hafizasi:
            st.text(f"🕒 [{sohbet['tarih']}]")
            st.markdown(f"**Siz:** {sohbet['kullanici']}")
            st.markdown(f"**Rosa:** {sohbet['rosa']}")
            st.markdown("---")
    else:
        st.write("*Rosa ile henüz geçmiş bir anınız yok, ilk mesajı yazın!*")

    # CANLI SOHBET KUTUSU
    st.subheader("💬 Rosa ile Konuş")
    
    # Her mesaj gönderildiğinde kutunun temizlenmesi için form kullanıyoruz
    with st.form(key="mesaj_formu", clear_on_submit=True):
        kullanici_mesaji = st.text_input("Rosa'ya bir şey söyleyin...", placeholder="Örn: Selam Rosa, sana bir sır vereyim mi?")
        gonder_butonu = st.form_submit_button(label="Gönder 🚀")

    if gonder_butonu and kullanici_mesaji:
        rosa_cevabi = f"Bak sen hele! '{kullanici_mesaji}' dedin demek. Bunu aklıma yazdım, hayatta unutmam!"
        
        # Yeni konuşmayı tarihle birlikte hafıza listesine ekle
        yeni_ani = {
            "tarih": datetime.now().strftime("%d.%m.%Y %H:%M"),
            "kullanici": kullanici_mesaji,
            "rosa": rosa_cevabi
        }
        
        st.session_state.sohbet_hafizasi.append(yeni_ani)
        
        # HAFIZAYI TELEFONA KAYDET
        hafizaya_kaydet(st.session_state.sohbet_hafizasi)
        
        # Sayfayı yenile ki yeni mesaj ekranda hemen dursun
        st.rerun()
          
