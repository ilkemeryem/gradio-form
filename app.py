import os
import csv
import pandas as pd
import gradio as gr

# CSV Dosyası Yolu
CSV_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "form.csv")
COLUMNS = ["Ad", "Soyad", "E-posta", "Yaş", "Cinsiyet", "Bölüm", "İş durumu"]

# Varsayılan Seçenekler
BOLUM_OPTIONS = [
    "Yazılım Mühendisliği",
    "Bilgisayar Mühendisliği",
    "Veri Bilimi",
    "Yapay Zeka Mühendisliği",
    "Bilişim Sistemleri",
    "Makine Öğrenmesi"
]

IS_DURUMU_OPTIONS = [
    "Çalışıyor",
    "İş Arıyor",
    "Freelance",
    "Öğrenci",
    "Yapay zekaya kaptırmadı (şimdilik)"
]

def init_csv():
    """CSV dosyası yoksa başlık satırı ile oluşturur."""
    if not os.path.exists(CSV_FILE):
        df = pd.DataFrame(columns=COLUMNS)
        df.to_csv(CSV_FILE, index=False, encoding="utf-8")

def read_data():
    """CSV dosyasını okuyup DataFrame döndürür."""
    init_csv()
    try:
        df = pd.read_csv(CSV_FILE, encoding="utf-8", dtype=str)
        df = df.fillna("")
        for col in COLUMNS:
            if col not in df.columns:
                df[col] = ""
        return df[COLUMNS]
    except Exception as e:
        print(f"CSV okuma hatası: {e}")
        return pd.DataFrame(columns=COLUMNS)

def generate_html_table(df):
    """DataFrame'i ultra hızlı yüklenen modern bir HTML tabloya dönüştürür."""
    if df.empty:
        return "<div style='text-align:center; padding: 24px; color: #6b7280; font-size: 15px;'>Henüz kayıtlı veri bulunmamaktadır.</div>"
    
    rows_html = ""
    for idx, row in df.iterrows():
        bg = "#ffffff" if idx % 2 == 0 else "#f9fafb"
        rows_html += f"""
        <tr style="background-color: {bg}; border-bottom: 1px solid #e5e7eb; transition: background 0.2s;">
            <td style="padding: 10px 14px; font-weight: 600; color: #111827;">{row.get('Ad', '')}</td>
            <td style="padding: 10px 14px; color: #374151;">{row.get('Soyad', '')}</td>
            <td style="padding: 10px 14px; color: #2563eb;">{row.get('E-posta', '')}</td>
            <td style="padding: 10px 14px; color: #4b5563;">{row.get('Yaş', '')}</td>
            <td style="padding: 10px 14px; color: #4b5563;">{row.get('Cinsiyet', '')}</td>
            <td style="padding: 10px 14px;"><span style="background-color:#e0e7ff; color:#3730a3; padding:4px 10px; border-radius:12px; font-size:12px; font-weight:500;">{row.get('Bölüm', '')}</span></td>
            <td style="padding: 10px 14px;"><span style="background-color:#ecfdf5; color:#065f46; padding:4px 10px; border-radius:12px; font-size:12px; font-weight:500;">{row.get('İş durumu', '')}</span></td>
        </tr>
        """
    
    html = f"""
    <div style="overflow-x: auto; border: 1px solid #d1d5db; border-radius: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.04); margin-top: 10px;">
    <table style="width: 100%; border-collapse: collapse; text-align: left; font-size: 14px; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;">
        <thead>
            <tr style="background-color: #f3f4f6; border-bottom: 2px solid #d1d5db; color: #1f2937;">
                <th style="padding: 12px 14px;">Ad</th>
                <th style="padding: 12px 14px;">Soyad</th>
                <th style="padding: 12px 14px;">E-posta</th>
                <th style="padding: 12px 14px;">Yaş</th>
                <th style="padding: 12px 14px;">Cinsiyet</th>
                <th style="padding: 12px 14px;">Bölüm</th>
                <th style="padding: 12px 14px;">İş Durumu</th>
            </tr>
        </thead>
        <tbody>
            {rows_html}
        </tbody>
    </table>
    </div>
    """
    return html

def get_stats(df=None):
    """Özet istatistikler üretir."""
    if df is None:
        df = read_data()
    total_records = len(df)
    if total_records == 0:
        return "0", "-", "-"
    
    try:
        ages = pd.to_numeric(df["Yaş"], errors="coerce").dropna()
        avg_age_str = str(round(ages.mean(), 1)) if not ages.empty else "-"
    except:
        avg_age_str = "-"
        
    try:
        dept_counts = df["Bölüm"].value_counts()
        top_bolum = dept_counts.index[0] if not dept_counts.empty else "-"
    except:
        top_bolum = "-"
        
    return str(total_records), avg_age_str, str(top_bolum)

def add_record(ad, soyad, eposta, yas, cinsiyet, bolum, is_durumu):
    """Yeni kaydı CSV dosyasına ekler."""
    if not ad or not str(ad).strip():
        df = read_data()
        return "⚠️ **Hata:** Lütfen 'Ad' alanını doldurunuz!", generate_html_table(df), *get_stats(df)
    if not soyad or not str(soyad).strip():
        df = read_data()
        return "⚠️ **Hata:** Lütfen 'Soyad' alanını doldurunuz!", generate_html_table(df), *get_stats(df)
    if not eposta or not str(eposta).strip() or "@" not in str(eposta) or "." not in str(eposta):
        df = read_data()
        return "⚠️ **Hata:** Geçerli bir E-posta adresi giriniz!", generate_html_table(df), *get_stats(df)
    
    try:
        yas_val = int(yas)
        if yas_val < 1 or yas_val > 120:
            raise ValueError()
    except:
        df = read_data()
        return "⚠️ **Hata:** Lütfen geçerli bir yaş giriniz (1-120)!", generate_html_table(df), *get_stats(df)

    new_row = [
        str(ad).strip(),
        str(soyad).strip(),
        str(eposta).strip(),
        str(int(yas)),
        str(cinsiyet),
        str(bolum),
        str(is_durumu)
    ]

    try:
        init_csv()
        with open(CSV_FILE, mode="a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(new_row)
            
        updated_df = read_data()
        total_rec, avg_age, top_b = get_stats(updated_df)
        
        success_msg = f"✅ **Başarılı:** Kayıt eklendi — {ad.strip()} {soyad.strip()}"
        return success_msg, generate_html_table(updated_df), total_rec, avg_age, top_b
    except Exception as e:
        df = read_data()
        return f"❌ **Hata:** {str(e)}", generate_html_table(df), *get_stats(df)

def search_records(query):
    """Verileri arama sorgusuna göre filtreler."""
    df = read_data()
    if not query or not str(query).strip():
        return generate_html_table(df)
    
    q = str(query).strip().lower()
    mask = df.apply(lambda row: row.astype(str).str.lower().str.contains(q, na=False).any(), axis=1)
    filtered_df = df[mask]
    return generate_html_table(filtered_df)

def clear_inputs():
    """Form girdilerini temizler."""
    return "", "", "", 25, "Erkek", "Yazılım Mühendisliği", "Çalışıyor", ""

def refresh_view():
    """Tabloyu ve istatistikleri yeniler."""
    df = read_data()
    total_rec, avg_age, top_b = get_stats(df)
    return generate_html_table(df), total_rec, avg_age, top_b

with gr.Blocks(title="Kayıt Formu - Gradio") as demo:
    gr.Markdown("# 📋 Form Kayıt ve Yönetim Sistemi")
    
    with gr.Tabs():
        # TAB 1: YENİ KAYIT
        with gr.TabItem("📝 Yeni Kayıt Ekle"):
            with gr.Row():
                with gr.Column():
                    ad_input = gr.Textbox(label="Ad", placeholder="Örn: Ahmet")
                    soyad_input = gr.Textbox(label="Soyad", placeholder="Örn: Yılmaz")
                    eposta_input = gr.Textbox(label="E-posta", placeholder="Örn: ahmet@example.com")
                    yas_input = gr.Number(label="Yaş", value=25, precision=0, minimum=1, maximum=120)
                
                with gr.Column():
                    cinsiyet_input = gr.Radio(choices=["Erkek", "Kadın", "Diğer"], value="Erkek", label="Cinsiyet")
                    bolum_input = gr.Dropdown(choices=BOLUM_OPTIONS, value="Yazılım Mühendisliği", label="Bölüm", allow_custom_value=True)
                    is_durumu_input = gr.Dropdown(choices=IS_DURUMU_OPTIONS, value="Çalışıyor", label="İş Durumu", allow_custom_value=True)
            
            with gr.Row():
                submit_btn = gr.Button("💾 Kaydet", variant="primary")
                clear_btn = gr.Button("🧹 Temizle", variant="secondary")
            
            status_output = gr.Markdown()
            
        # TAB 2: VERİLER & İSTATİSTİKLER (Ultra Hızlı HTML Render)
        with gr.TabItem("📊 Kayıtlı Veriler"):
            with gr.Row():
                stat_total = gr.Textbox(label="Toplam Kayıt Sayısı", interactive=False)
                stat_avg_age = gr.Textbox(label="Ortalama Yaş", interactive=False)
                stat_top_dept = gr.Textbox(label="En Çok Kayıtlı Bölüm", interactive=False)
            
            with gr.Row():
                search_input = gr.Textbox(label="🔍 Ara", placeholder="Aramak istediğiniz metni yazıp Enter'a basın...", scale=3)
                search_btn = gr.Button("🔍 Ara", scale=1)
                refresh_btn = gr.Button("🔄 Yenile", scale=1)
                
            table_output = gr.HTML(value=generate_html_table(read_data()))

    # Etkinlikler
    submit_btn.click(
        fn=add_record,
        inputs=[ad_input, soyad_input, eposta_input, yas_input, cinsiyet_input, bolum_input, is_durumu_input],
        outputs=[status_output, table_output, stat_total, stat_avg_age, stat_top_dept]
    )
    
    clear_btn.click(
        fn=clear_inputs,
        inputs=None,
        outputs=[ad_input, soyad_input, eposta_input, yas_input, cinsiyet_input, bolum_input, is_durumu_input, status_output]
    )
    
    search_btn.click(fn=search_records, inputs=[search_input], outputs=[table_output])
    search_input.submit(fn=search_records, inputs=[search_input], outputs=[table_output])
    
    refresh_btn.click(fn=refresh_view, inputs=None, outputs=[table_output, stat_total, stat_avg_age, stat_top_dept])
    
    demo.load(fn=refresh_view, inputs=None, outputs=[table_output, stat_total, stat_avg_age, stat_top_dept])

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", share=True)
