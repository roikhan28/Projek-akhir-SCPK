import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
from matplotlib.gridspec import GridSpec
import warnings
warnings.filterwarnings('ignore')

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="SPK Tanaman Lahan Kering",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=DM+Sans:wght@300;400;500;600&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.main-title {
    font-family: 'DM Serif Display', serif;
    font-size: 2.6rem;
    color: #2D5016;
    line-height: 1.15;
    margin-bottom: 0.2rem;
}
.sub-title {
    color: #7A9A5A;
    font-size: 1rem;
    font-weight: 400;
    margin-bottom: 1.5rem;
    letter-spacing: 0.03em;
}
.metric-card {
    background: linear-gradient(135deg, #F0F7E6 0%, #E8F4D4 100%);
    border: 1px solid #B8D98D;
    border-radius: 12px;
    padding: 1rem 1.2rem;
    text-align: center;
}
.metric-card h3 {
    font-size: 1.8rem;
    color: #2D5016;
    margin: 0;
    font-family: 'DM Serif Display', serif;
}
.metric-card p {
    color: #5C7A3A;
    margin: 0;
    font-size: 0.82rem;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}
.stButton>button {
    background: linear-gradient(135deg, #3D7A1A, #5AAD2B);
    color: white;
    font-family: 'DM Sans', sans-serif;
    font-weight: 600;
    border: none;
    border-radius: 8px;
    padding: 0.6rem 2rem;
    font-size: 1rem;
    transition: all 0.2s;
    width: 100%;
}
.stButton>button:hover {
    background: linear-gradient(135deg, #2D5A10, #3D8A1A);
    box-shadow: 0 4px 15px rgba(61,122,26,0.35);
    transform: translateY(-1px);
}
.rank-gold   { color: #C9A227; font-weight: 700; font-size: 1.1rem; }
.rank-silver { color: #9E9E9E; font-weight: 700; font-size: 1.1rem; }
.rank-bronze { color: #A0522D; font-weight: 700; font-size: 1.1rem; }
.section-header {
    font-family: 'DM Serif Display', serif;
    color: #2D5016;
    font-size: 1.4rem;
    border-bottom: 2px solid #B8D98D;
    padding-bottom: 0.4rem;
    margin-bottom: 1rem;
}
.info-box {
    background: #F5F9EF;
    border-left: 4px solid #5AAD2B;
    border-radius: 4px;
    padding: 0.8rem 1rem;
    margin: 0.5rem 0;
    font-size: 0.9rem;
    color: #3A5A20;
}
</style>
""", unsafe_allow_html=True)

# ── Load Data ─────────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("Crop_recommendation.csv")
    return df

df = load_data()
all_crops = sorted(df['label'].unique().tolist())
# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🌿 Navigasi")
    page = st.radio(
        "",
        ["🏠 Beranda", "📊 Dataset", "⚙️ Hitung SPK", "📈 Visualisasi", "👥 Profil Kelompok"],
        label_visibility="collapsed"
    )
    st.markdown("---")
    st.markdown("""
    <div style='background:#F0F7E6;border-radius:10px;padding:1rem;font-size:0.82rem;color:#3A5A20;'>
    <b>📌 Info Aplikasi</b><br><br>
    Metode : <b>Weighted Product (WP)</b><br>
    Dataset : Crop Recommendation<br>
    Kriteria : 7 Faktor Tanah & Iklim<br>
    Jumlah Data : 2.200 baris
    </div>
    """, unsafe_allow_html=True)

# ═════════════════════════════════════════════════════════════════════════════
# PAGE 1 – BERANDA
# ═════════════════════════════════════════════════════════════════════════════
if page == "🏠 Beranda":
    st.markdown('<div class="main-title">🌾 Sistem Pendukung Keputusan<br>Penentuan Tanaman Lahan Kering</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Menggunakan Metode Weighted Product (WP) · SCPK 2025/2026</div>', unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown('<div class="metric-card"><h3>2.200</h3><p>Total Data</p></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="metric-card"><h3>22</h3><p>Jenis Tanaman</p></div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="metric-card"><h3>7</h3><p>Kriteria Penilaian</p></div>', unsafe_allow_html=True)
    with c4:
        st.markdown('<div class="metric-card"><h3>WP</h3><p>Metode SPK</p></div>', unsafe_allow_html=True)

    st.markdown("---")

    col_l, col_r = st.columns([3, 2])
    with col_l:
        st.markdown('<div class="section-header">Tentang Sistem</div>', unsafe_allow_html=True)
        st.markdown("""
        Sistem Pendukung Keputusan (SPK) ini dirancang untuk membantu petani dan penyuluh pertanian dalam
        **menentukan tanaman yang paling sesuai** untuk ditanam di lahan kering, berdasarkan kondisi tanah dan iklim setempat.

        **Metode Weighted Product (WP)** bekerja dengan cara mengalikan setiap nilai kriteria yang telah
        dipangkatkan dengan bobot kriterianya. Metode ini efektif karena:
        - Mempertimbangkan seluruh kriteria secara simultan
        - Bobot yang fleksibel sesuai prioritas pengguna
        - Hasil berupa skor relatif yang mudah diinterpretasi
        """)

    with col_r:
        st.markdown('<div class="section-header">Kriteria Penilaian</div>', unsafe_allow_html=True)
        kriteria_info = {
            "N (Nitrogen)": ("Kandungan N dalam tanah (mg/kg)", "Benefit"),
            "P (Phosphorus)": ("Kandungan P dalam tanah (mg/kg)", "Benefit"),
            "K (Kalium)": ("Kandungan K dalam tanah (mg/kg)", "Benefit"),
            "Suhu": ("Suhu udara rata-rata (°C)", "Benefit"),
            "Kelembaban": ("Kelembaban udara (%)", "Cost"),
            "pH Tanah": ("Tingkat keasaman tanah", "Benefit"),
            "Curah Hujan": ("Curah hujan tahunan (mm)", "Cost"),
        }
        for k, (desc, tipe) in kriteria_info.items():
            badge_color = "#27AE60" if tipe == "Benefit" else "#E74C3C"
            st.markdown(f"""
            <div style='display:flex;align-items:center;margin:0.3rem 0;font-size:0.85rem;'>
                <span style='background:{badge_color};color:white;border-radius:4px;
                padding:1px 7px;font-size:0.7rem;font-weight:600;margin-right:8px;min-width:50px;
                text-align:center;'>{tipe}</span>
                <b>{k}</b> &nbsp;—&nbsp; <span style='color:#666;'>{desc}</span>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown('<div class="info-box">💡 <b>Cara Penggunaan:</b> Pilih halaman <b>⚙️ Hitung SPK</b> di sidebar, atur bobot kriteria dan filter alternatif sesuai kondisi lahan Anda, lalu tekan tombol <b>Hitung WP</b> untuk melihat rekomendasi tanaman.</div>', unsafe_allow_html=True)


# ═════════════════════════════════════════════════════════════════════════════
# PAGE 2 – DATASET
# ═════════════════════════════════════════════════════════════════════════════
elif page == "📊 Dataset":
    st.markdown('<div class="main-title">📊 Dataset</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Crop Recommendation Dataset · 2.200 baris · 8 kolom</div>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        filter_crop = st.selectbox("Filter Tanaman", ["Semua"] + sorted(df['label'].unique().tolist()))
    with col2:
        n_show = st.selectbox("Tampilkan", [50, 100, 250, 500, "Semua"])
    with col3:
        sort_col = st.selectbox("Urutkan berdasarkan", df.columns.tolist())

    df_show = df.copy()
    if filter_crop != "Semua":
        df_show = df_show[df_show['label'] == filter_crop]

    df_show = df_show.sort_values(sort_col)

    if n_show != "Semua":
        df_show = df_show.head(int(n_show))

    st.markdown(f"**Menampilkan {len(df_show)} baris**")
    st.dataframe(df_show, use_container_width=True, height=420)

    st.markdown("---")
    st.markdown('<div class="section-header">Statistik Deskriptif</div>', unsafe_allow_html=True)
    st.dataframe(df.describe().round(3), use_container_width=True)


# ═════════════════════════════════════════════════════════════════════════════
# PAGE 3 – HITUNG SPK
# ═════════════════════════════════════════════════════════════════════════════
elif page == "⚙️ Hitung SPK":
    st.markdown('<div class="main-title">⚙️ Perhitungan SPK</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Metode Weighted Product (WP) · Penentuan Tanaman Lahan Kering</div>', unsafe_allow_html=True)

    # ── Konfigurasi ─────────────────────────────────────────────────────────
    st.markdown('<div class="section-header">1. Pilih Alternatif Tanaman</div>', unsafe_allow_html=True)

    all_crops = sorted(df['label'].unique().tolist())
    selected_crops = st.multiselect(
        "Pilih tanaman yang akan dibandingkan (min. 2):",
        all_crops,
        default=["rice", "maize", "chickpea", "cotton", "mungbean", "lentil", "pomegranate"]
    )

    if len(selected_crops) < 2:
        st.warning("⚠️ Pilih minimal 2 tanaman untuk melanjutkan.")
        st.stop()

    st.markdown('<div class="section-header">2. Atur Bobot Kriteria</div>', unsafe_allow_html=True)
    st.markdown('<div class="info-box">Bobot menunjukkan tingkat kepentingan setiap kriteria. Nilai lebih tinggi = lebih penting. Total bobot akan dinormalisasi otomatis.</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        w_n    = st.slider("🌱 Nitrogen (N)",        1, 10, 7, help="Kandungan N dalam tanah")
        w_p    = st.slider("🌿 Phosphorus (P)",      1, 10, 6, help="Kandungan P dalam tanah")
        w_k    = st.slider("🌾 Kalium (K)",           1, 10, 6, help="Kandungan K dalam tanah")
        w_temp = st.slider("🌡️ Suhu",                1, 10, 8, help="Suhu rata-rata (Benefit)")
    with col2:
        w_hum  = st.slider("💧 Kelembaban",          1, 10, 5, help="Kelembaban udara (Cost: semakin rendah semakin baik untuk lahan kering)")
        w_ph   = st.slider("🧪 pH Tanah",            1, 10, 7, help="Tingkat keasaman tanah (Benefit)")
        w_rain = st.slider("🌧️ Curah Hujan",        1, 10, 4, help="Curah hujan tahunan (Cost: lahan kering = curah hujan rendah)")

    weights_raw = np.array([w_n, w_p, w_k, w_temp, w_hum, w_ph, w_rain], dtype=float)
    # tipe kriteria: 1 = benefit, -1 = cost
    types = np.array([1, 1, 1, 1, -1, 1, -1])
    weights_norm = weights_raw / weights_raw.sum()

    # tampil bobot
    st.markdown("**Bobot Ternormalisasi:**")
    w_df = pd.DataFrame({
        "Kriteria": ["N", "P", "K", "Suhu", "Kelembaban", "pH", "Curah Hujan"],
        "Tipe": ["Benefit", "Benefit", "Benefit", "Benefit", "Cost", "Benefit", "Cost"],
        "Bobot Asli": weights_raw.astype(int),
        "Bobot Normalisasi": [f"{w:.4f}" for w in weights_norm],
        "Pangkat (w×tipe)": [f"{w*t:+.4f}" for w, t in zip(weights_norm, types)]
    })
    st.dataframe(w_df, use_container_width=True, hide_index=True)

    st.markdown("---")
    st.markdown('<div class="section-header">3. Eksekusi Perhitungan</div>', unsafe_allow_html=True)

    hitung_btn = st.button("🚀 Hitung WP Sekarang", use_container_width=True)

    if hitung_btn:
        # ── Buat matriks alternatif (rata-rata tiap crop) ─────────────────
        cols = ['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']
        df_alt = df[df['label'].isin(selected_crops)].groupby('label')[cols].mean()
        df_alt = df_alt.loc[selected_crops]

        st.markdown("#### 📋 Matriks Keputusan (Nilai Rata-Rata per Tanaman)")
        display_alt = df_alt.copy()
        display_alt.columns = ["N", "P", "K", "Suhu(°C)", "Kelembaban(%)", "pH", "Curah Hujan(mm)"]
        st.dataframe(display_alt.round(3), use_container_width=True)

        # ── Langkah WP ────────────────────────────────────────────────────
        # Vektor S: produk x_ij^(w_j * tipe_j) untuk setiap alternatif
        X = df_alt.values  # shape: (n_alt, 7)
        exponents = weights_norm * types  # w_j * tipe_j

        S = np.prod(np.power(X, exponents), axis=1)

        # Vektor V: normalisasi S
        V = S / S.sum()

        # ── Tabel Vektor S ────────────────────────────────────────────────
        st.markdown("#### 🔢 Vektor S (Nilai Preferensi Awal)")
        st.markdown("""
        <div class="info-box">
        Formula WP: <b>S<sub>i</sub> = ∏ (x<sub>ij</sub>)<sup>w<sub>j</sub></sup></b>
        · Untuk kriteria <i>Benefit</i>: pangkat positif (+w) · Untuk kriteria <i>Cost</i>: pangkat negatif (−w)
        </div>
        """, unsafe_allow_html=True)

        s_df = pd.DataFrame({
            "Tanaman": selected_crops,
            "Nilai S": [f"{s:.6f}" for s in S],
        })
        st.dataframe(s_df, use_container_width=True, hide_index=True)

        # ── Tabel Vektor V (Hasil Akhir) ──────────────────────────────────
        st.markdown("#### 🏆 Vektor V (Skor Akhir & Peringkat)")
        st.markdown("""
        <div class="info-box">
        Formula: <b>V<sub>i</sub> = S<sub>i</sub> / Σ S<sub>i</sub></b>
        · Semakin tinggi nilai V → semakin direkomendasikan untuk lahan kering.
        </div>
        """, unsafe_allow_html=True)

        result_df = pd.DataFrame({
            "Tanaman": selected_crops,
            "Nilai S": S,
            "Nilai V (Skor WP)": V,
        }).sort_values("Nilai V (Skor WP)", ascending=False).reset_index(drop=True)

        result_df.insert(0, "Peringkat", range(1, len(result_df) + 1))

        def medal(r):
            if r == 1: return "🥇"
            if r == 2: return "🥈"
            if r == 3: return "🥉"
            return f"#{r}"

        result_df["Medal"] = result_df["Peringkat"].apply(medal)
        result_df["Nilai S"] = result_df["Nilai S"].apply(lambda x: f"{x:.6f}")
        result_df["Nilai V (Skor WP)"] = result_df["Nilai V (Skor WP)"].apply(lambda x: f"{x:.6f}")

        cols_order = ["Medal", "Peringkat", "Tanaman", "Nilai S", "Nilai V (Skor WP)"]
        st.dataframe(result_df[cols_order], use_container_width=True, hide_index=True)

        # ── Rekomendasi Utama ─────────────────────────────────────────────
        top1 = result_df.iloc[0]["Tanaman"]
        top1_score = result_df.iloc[0]["Nilai V (Skor WP)"]
        st.success(f"✅ **Tanaman Terbaik untuk Lahan Kering: {top1.upper()}** (Skor WP = {top1_score})")

        # ── Grafik Hasil ──────────────────────────────────────────────────
        st.markdown("#### 📊 Visualisasi Hasil WP")
        result_sorted = result_df.copy()
        result_sorted["Nilai V num"] = result_sorted["Nilai V (Skor WP)"].astype(float)

        fig, ax = plt.subplots(figsize=(10, 5))
        fig.patch.set_facecolor('#F5F9EF')
        ax.set_facecolor('#F5F9EF')

        colors = ['#2D7A1A' if i == 0 else '#5AAD2B' if i == 1 else '#8FCC5A' if i == 2 else '#B8D98D'
                  for i in range(len(result_sorted))]
        bars = ax.barh(result_sorted["Tanaman"][::-1], result_sorted["Nilai V num"][::-1],
                       color=colors[::-1], height=0.6, edgecolor='white', linewidth=0.5)

        for bar, val in zip(bars, result_sorted["Nilai V num"][::-1]):
            ax.text(bar.get_width() + 0.0002, bar.get_y() + bar.get_height()/2,
                    f'{val:.5f}', va='center', fontsize=9, color='#2D5016', fontweight='600')

        ax.set_xlabel("Skor WP (Nilai V)", fontsize=10, color='#3A5A20')
        ax.set_title("Peringkat Tanaman Berdasarkan Metode Weighted Product (WP)", 
                     fontsize=13, color='#2D5016', fontweight='bold', pad=15)
        ax.spines[['top', 'right', 'left']].set_visible(False)
        ax.tick_params(colors='#3A5A20')
        ax.grid(axis='x', alpha=0.3, color='#8FCC5A')
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()

        st.session_state['wp_result'] = result_df
        st.session_state['wp_done'] = True


# ═════════════════════════════════════════════════════════════════════════════
# PAGE 4 – VISUALISASI
# ═════════════════════════════════════════════════════════════════════════════
elif page == "📈 Visualisasi":
    st.markdown('<div class="main-title">📈 Visualisasi Analitik</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Eksplorasi data kriteria dan distribusi tanaman</div>', unsafe_allow_html=True)

    # ── Grafik 1: Distribusi Jumlah Data per Tanaman ─────────────────────────
    st.markdown('<div class="section-header">Grafik 1 · Distribusi Data per Tanaman</div>', unsafe_allow_html=True)
    crop_counts = df['label'].value_counts()
    fig1, ax1 = plt.subplots(figsize=(12, 5))
    fig1.patch.set_facecolor('#F5F9EF')
    ax1.set_facecolor('#F5F9EF')
    palette = sns.color_palette("YlGn", len(crop_counts))
    bars = ax1.bar(crop_counts.index, crop_counts.values, color=palette, edgecolor='white', linewidth=0.7)
    for bar, val in zip(bars, crop_counts.values):
        ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                 str(val), ha='center', va='bottom', fontsize=8, color='#2D5016')
    ax1.set_xlabel("Tanaman", fontsize=10, color='#3A5A20')
    ax1.set_ylabel("Jumlah Data", fontsize=10, color='#3A5A20')
    ax1.set_title("Jumlah Sampel per Jenis Tanaman dalam Dataset", fontsize=13, color='#2D5016', fontweight='bold')
    plt.xticks(rotation=40, ha='right', fontsize=8.5, color='#3A5A20')
    ax1.spines[['top', 'right']].set_visible(False)
    ax1.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    st.pyplot(fig1)
    plt.close()

    # ── Grafik 2: Heatmap Rata-Rata Kriteria per Tanaman ─────────────────────
    st.markdown('<div class="section-header">Grafik 2 · Heatmap Rata-Rata Kriteria per Tanaman (Normalized)</div>', unsafe_allow_html=True)
    cols = ['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']
    heatmap_df = df.groupby('label')[cols].mean()
    heatmap_norm = (heatmap_df - heatmap_df.min()) / (heatmap_df.max() - heatmap_df.min())
    heatmap_norm.columns = ["N", "P", "K", "Suhu", "Kelembaban", "pH", "Curah Hujan"]

    fig2, ax2 = plt.subplots(figsize=(12, 9))
    fig2.patch.set_facecolor('#F5F9EF')
    sns.heatmap(heatmap_norm, annot=True, fmt=".2f", cmap="YlGn",
                linewidths=0.5, linecolor='white', ax=ax2,
                cbar_kws={"shrink": 0.8, "label": "Nilai Ternormalisasi (0–1)"},
                annot_kws={"size": 8})
    ax2.set_title("Heatmap Nilai Rata-Rata Kriteria per Tanaman (Ternormalisasi)", 
                  fontsize=13, color='#2D5016', fontweight='bold', pad=12)
    ax2.set_xlabel("Kriteria", fontsize=10, color='#3A5A20')
    ax2.set_ylabel("Tanaman", fontsize=10, color='#3A5A20')
    plt.tight_layout()
    st.pyplot(fig2)
    plt.close()

    # ── Grafik 3: Box Plot pH & Curah Hujan ──────────────────────────────────
    st.markdown('<div class="section-header">Grafik 3 · Distribusi pH Tanah per Tanaman</div>', unsafe_allow_html=True)
    fig3, ax3 = plt.subplots(figsize=(13, 5))
    fig3.patch.set_facecolor('#F5F9EF')
    ax3.set_facecolor('#F5F9EF')
    order = df.groupby('label')['ph'].median().sort_values().index
    sns.boxplot(data=df, x='label', y='ph', order=order, ax=ax3,
                palette="YlGn", linewidth=0.8, fliersize=3)
    ax3.axhline(y=7, color='#C0392B', linestyle='--', linewidth=1.2, alpha=0.8, label='pH Netral (7.0)')
    ax3.set_xlabel("Tanaman", fontsize=10, color='#3A5A20')
    ax3.set_ylabel("pH Tanah", fontsize=10, color='#3A5A20')
    ax3.set_title("Distribusi pH Tanah yang Dibutuhkan per Jenis Tanaman", fontsize=13, color='#2D5016', fontweight='bold')
    plt.xticks(rotation=40, ha='right', fontsize=8.5)
    ax3.legend(fontsize=9)
    ax3.spines[['top', 'right']].set_visible(False)
    ax3.grid(axis='y', alpha=0.25)
    plt.tight_layout()
    st.pyplot(fig3)
    plt.close()

    # ── Grafik 4: Scatter plot Curah Hujan vs Kelembaban ─────────────────────
    st.markdown('<div class="section-header">Grafik 4 · Curah Hujan vs Kelembaban (Kriteria Lahan Kering)</div>', unsafe_allow_html=True)
    
    top_crops = crop_counts.head(10).index.tolist()
    df_scatter = df[df['label'].isin(top_crops)].sample(500, random_state=42)

    fig4, ax4 = plt.subplots(figsize=(10, 6))
    fig4.patch.set_facecolor('#F5F9EF')
    ax4.set_facecolor('#F5F9EF')
    palette_s = sns.color_palette("tab10", len(top_crops))
    for i, crop in enumerate(top_crops):
        sub = df_scatter[df_scatter['label'] == crop]
        ax4.scatter(sub['rainfall'], sub['humidity'], alpha=0.55, s=30,
                    color=palette_s[i], label=crop, edgecolors='white', linewidths=0.3)
    ax4.axvline(x=100, color='#C0392B', linestyle='--', linewidth=1.2, alpha=0.8, label='Batas lahan kering (100mm)')
    ax4.set_xlabel("Curah Hujan (mm)", fontsize=10, color='#3A5A20')
    ax4.set_ylabel("Kelembaban (%)", fontsize=10, color='#3A5A20')
    ax4.set_title("Sebaran Curah Hujan vs Kelembaban per Tanaman", fontsize=13, color='#2D5016', fontweight='bold')
    ax4.legend(fontsize=8, bbox_to_anchor=(1.01, 1), loc='upper left', framealpha=0.6)
    ax4.spines[['top', 'right']].set_visible(False)
    ax4.grid(alpha=0.2)
    plt.tight_layout()
    st.pyplot(fig4)
    plt.close()

    # ── Grafik 5: Radar Chart rata-rata kriteria top 5 tanaman ───────────────
    st.markdown('<div class="section-header">Grafik 5 · Radar Chart Profil Kriteria Tanaman Terpilih</div>', unsafe_allow_html=True)

    radar_crops = st.multiselect("Pilih 2–5 tanaman untuk radar chart:", all_crops,
                                  default=["rice", "maize", "cotton", "lentil", "pomegranate"])
    if len(radar_crops) >= 2:
        cols_r = ['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']
        labels_r = ["N", "P", "K", "Suhu", "Kelembaban", "pH", "Curah Hujan"]
        N_r = len(labels_r)
        angles = np.linspace(0, 2 * np.pi, N_r, endpoint=False).tolist()
        angles += angles[:1]

        fig5, ax5 = plt.subplots(figsize=(7, 7), subplot_kw=dict(polar=True))
        fig5.patch.set_facecolor('#F5F9EF')
        ax5.set_facecolor('#F5F9EF')
        colors_r = sns.color_palette("Dark2", len(radar_crops))

        norm_df = df.groupby('label')[cols_r].mean()
        norm_df = (norm_df - norm_df.min()) / (norm_df.max() - norm_df.min())

        for i, crop in enumerate(radar_crops):
            if crop not in norm_df.index:
                continue
            values = norm_df.loc[crop].tolist()
            values += values[:1]
            ax5.plot(angles, values, color=colors_r[i], linewidth=2, linestyle='solid', label=crop)
            ax5.fill(angles, values, color=colors_r[i], alpha=0.12)

        ax5.set_xticks(angles[:-1])
        ax5.set_xticklabels(labels_r, fontsize=11, color='#2D5016', fontweight='600')
        ax5.set_yticklabels([])
        ax5.set_title("Profil Kriteria Tanaman (Ternormalisasi)", fontsize=13,
                      color='#2D5016', fontweight='bold', pad=20)
        ax5.legend(loc='upper right', bbox_to_anchor=(1.35, 1.15), fontsize=10)
        ax5.grid(color='#8FCC5A', alpha=0.4)
        plt.tight_layout()
        st.pyplot(fig5)
        plt.close()


# ═════════════════════════════════════════════════════════════════════════════
# PAGE 5 – PROFIL KELOMPOK
# ═════════════════════════════════════════════════════════════════════════════
elif page == "👥 Profil Kelompok":
    st.markdown('<div class="main-title">👥 Profil Kelompok</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Praktikum SCPK 2025/2026</div>', unsafe_allow_html=True)

    st.markdown("---")
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div style='background:linear-gradient(135deg,#F0F7E6,#E0F0C8);border-radius:14px;
        padding:1.8rem;border:1px solid #B8D98D;'>
        <div style='font-family:DM Serif Display,serif;font-size:1.5rem;color:#2D5016;margin-bottom:1rem;'>
        👤 Anggota 1</div>
        <p><b>Nama :</b> [Nama Anggota 1]</p>
        <p><b>NIM &nbsp;:</b> [NIM Anggota 1]</p>
        <p><b>Kelas :</b> [Kelas]</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div style='background:linear-gradient(135deg,#F0F7E6,#E0F0C8);border-radius:14px;
        padding:1.8rem;border:1px solid #B8D98D;'>
        <div style='font-family:DM Serif Display,serif;font-size:1.5rem;color:#2D5016;margin-bottom:1rem;'>
        👤 Anggota 2</div>
        <p><b>Nama :</b> [Nama Anggota 2]</p>
        <p><b>NIM &nbsp;:</b> [NIM Anggota 2]</p>
        <p><b>Kelas :</b> [Kelas]</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("""
    <div style='background:#F5F9EF;border-radius:14px;padding:1.8rem;border:1px solid #B8D98D;'>
    <div style='font-family:DM Serif Display,serif;font-size:1.3rem;color:#2D5016;margin-bottom:1rem;'>
    📁 Informasi Proyek</div>
    <table style='width:100%;font-size:0.92rem;'>
    <tr><td style='color:#666;width:200px;'>Judul Proyek</td>
        <td><b>SPK Penentuan Tanaman yang Sesuai di Lahan Kering</b></td></tr>
    <tr><td style='color:#666;'>Metode</td><td>Weighted Product (WP)</td></tr>
    <tr><td style='color:#666;'>Dataset</td><td>Crop Recommendation (Kaggle)</td></tr>
    <tr><td style='color:#666;'>Jumlah Data</td><td>2.200 baris, 7 kriteria</td></tr>
    <tr><td style='color:#666;'>Mata Kuliah</td><td>Sistem Cerdas Pendukung Keputusan (SCPK)</td></tr>
    <tr><td style='color:#666;'>Tahun Akademik</td><td>2025/2026</td></tr>
    </table>
    </div>
    """, unsafe_allow_html=True)
