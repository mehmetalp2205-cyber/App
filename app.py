import streamlit as st
import pandas as pd
import os

# --- AYARLAR ---
DOSYA_ADI = 'anket_sonuclari.csv'

# --- BAŞLIK VE GİRİŞ ---
st.set_page_config(page_title="Müşteri Anketi", page_icon="📝")
st.title("📝 Müşteri Memnuniyet Anketi")
st.write("Lütfen hizmetimiz hakkındaki düşüncelerinizi paylaşın.")

# --- FORM ALANI ---
with st.form("anket_formu", clear_on_submit=True):
    isim = st.text_input("Adınız Soyadınız (İsteğe bağlı):")
    
    yas = st.number_input("Yaşınız:", min_value=10, max_value=100, step=1)
    
    memnuniyet = st.selectbox(
        "Hizmetimizden ne kadar memnun kaldınız?",
        ["Çok Memnunum", "Memnunum", "Kararsızım", "Memnun Değilim", "Hiç Memnun Değilim"]
    )
    
    yorum = st.text_area("Eklemek istediğiniz notlar:")
    
    gonder_butonu = st.form_submit_button("Anketi Gönder")

# --- KAYIT İŞLEMİ ---
if gonder_butonu:
    # Yeni veriyi hazırla
    yeni_veri = {
        "İsim": [isim if isim else "Anonim"],
        "Yaş": [yas],
        "Memnuniyet": [memnuniyet],
        "Yorum": [yorum]
    }
    yeni_df = pd.DataFrame(yeni_veri)

    # Dosya varsa ekle, yoksa oluştur
    if not os.path.exists(DOSYA_ADI):
        yeni_df.to_csv(DOSYA_ADI, index=False)
    else:
        yeni_df.to_csv(DOSYA_ADI, mode='a', header=False, index=False)
    
    st.success("✅ Teşekkürler! Cevabınız başarıyla kaydedildi.")

# --- YÖNETİCİ PANELİ (Sadece verileri görmek için) ---
st.divider() # Araya çizgi çek
st.subheader("📊 Yönetici Paneli (Canlı Sonuçlar)")

if os.path.exists(DOSYA_ADI):
    df = pd.read_csv(DOSYA_ADI)
    st.dataframe(df) # Tabloyu göster
    
    # Basit bir istatistik
    st.write(f"Toplam Katılımcı Sayısı: **{len(df)}**")
else:
    st.info("Henüz hiç veri girişi yapılmadı.")