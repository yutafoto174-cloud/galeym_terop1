import streamlit as st
import urllib.parse

# ─────────────────────────────────────────────
# 1. PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Galeym Terop — Sewa Tenda Profesional",
    page_icon="⛺",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ─────────────────────────────────────────────
# 2. GLOBAL CSS — Luxury Dark Gold Theme
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;600;700&family=DM+Sans:wght@300;400;500;600&display=swap');

/* ── Root Variables ────────────────────────── */
:root {
    --gold:      #C9A84C;
    --gold-lt:   #E8CC85;
    --gold-dk:   #8A6B28;
    --dark:      #0C0E14;
    --dark-2:    #12151E;
    --dark-3:    #1A1E2B;
    --dark-4:    #232840;
    --text:      #E8E4DC;
    --text-dim:  #9A9480;
    --white:     #FFFFFF;
    --radius:    10px;
}

/* ── Base Reset ────────────────────────────── */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif !important;
    background-color: var(--dark) !important;
    color: var(--text) !important;
}
.stApp {
    background: var(--dark) !important;
    background-image:
        radial-gradient(ellipse 80% 50% at 50% -10%, rgba(201,168,76,0.07) 0%, transparent 60%),
        radial-gradient(ellipse 60% 40% at 80% 110%, rgba(201,168,76,0.04) 0%, transparent 60%);
    min-height: 100vh;
}

/* ── Hide Streamlit chrome ─────────────────── */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 0 !important; max-width: 100% !important; }

/* ── Gold Divider Line ─────────────────────── */
hr { border: none; border-top: 1px solid rgba(201,168,76,0.2); margin: 24px 0; }

/* ── TOP TOPBAR ────────────────────────────── */
.topbar {
    background: var(--dark-2);
    border-bottom: 1px solid rgba(201,168,76,0.15);
    padding: 12px 60px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 14px;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    color: var(--text-dim);
}
.topbar span { color: var(--gold); font-weight: 600; }

/* ── HERO SECTION ──────────────────────────── */
.hero {
    text-align: center;
    padding: 80px 40px 60px;
    position: relative;
}
.hero-badge {
    display: inline-block;
    background: transparent;
    border: 1px solid var(--gold-dk);
    color: var(--gold);
    font-size: 14px;
    font-weight: 600;
    letter-spacing: 4px;
    text-transform: uppercase;
    padding: 8px 24px;
    border-radius: 2px;
    margin-bottom: 24px;
}
.hero h1 {
    font-family: 'Cormorant Garamond', serif !important;
    font-size: clamp(60px, 9vw, 108px) !important;
    font-weight: 700 !important;
    line-height: 1.0 !important;
    color: var(--white) !important;
    margin: 0 0 6px !important;
    letter-spacing: -1px;
}
.hero h1 em {
    font-style: italic;
    color: var(--gold) !important;
}
.hero-sub {
    font-size: 17px;
    color: var(--text-dim);
    letter-spacing: 3px;
    text-transform: uppercase;
    margin-top: 16px;
    margin-bottom: 40px;
}
.hero-price-pill {
    display: inline-flex;
    align-items: center;
    gap: 16px;
    background: linear-gradient(135deg, rgba(201,168,76,0.12), rgba(201,168,76,0.06));
    border: 1px solid rgba(201,168,76,0.35);
    border-radius: 50px;
    padding: 16px 40px;
    font-size: 22px;
    font-weight: 600;
    color: var(--gold-lt);
}
.hero-price-pill .price-label {
    font-size: 13px;
    font-weight: 400;
    color: var(--text-dim);
    letter-spacing: 2px;
    text-transform: uppercase;
}

/* ── PROMO BANNER ──────────────────────────── */
.promo-banner {
    background: linear-gradient(90deg, var(--dark-2) 0%, var(--dark-4) 50%, var(--dark-2) 100%);
    border-top: 1px solid rgba(201,168,76,0.2);
    border-bottom: 1px solid rgba(201,168,76,0.2);
    padding: 18px 60px;
    text-align: center;
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 16px;
    flex-wrap: wrap;
}
.promo-badge {
    background: var(--gold);
    color: #000;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 2px;
    text-transform: uppercase;
    padding: 6px 14px;
    border-radius: 2px;
}
.promo-text { font-size: 17px; color: var(--text); }
.promo-text strong { color: var(--gold-lt); }

/* ── TAB NAVIGATION ────────────────────────── */
div[data-testid="stTabs"] {
    padding: 0 60px;
}
div[data-testid="stTabs"] [role="tablist"] {
    border-bottom: 1px solid rgba(201,168,76,0.15) !important;
    gap: 0 !important;
    background: transparent !important;
    justify-content: center !important;
    display: flex !important;
}
div[data-testid="stTabs"] button {
    background: transparent !important;
    border: none !important;
    border-bottom: 3px solid transparent !important;
    border-radius: 0 !important;
    padding: 20px 48px !important;
    margin-bottom: -1px !important;
    transition: all 0.2s ease !important;
}
div[data-testid="stTabs"] button[aria-selected="true"] {
    border-bottom: 3px solid var(--gold) !important;
    background: transparent !important;
}
div[data-testid="stTabs"] button p {
    font-size: 17px !important;
    font-weight: 700 !important;
    letter-spacing: 2.5px !important;
    text-transform: uppercase !important;
    color: var(--text-dim) !important;
}
div[data-testid="stTabs"] button[aria-selected="true"] p {
    color: var(--gold) !important;
}
div[data-testid="stTabContent"] {
    padding: 40px 0 !important;
}

/* ── SECTION TITLE ─────────────────────────── */
.section-eyebrow {
    font-size: 13px;
    font-weight: 600;
    letter-spacing: 4px;
    text-transform: uppercase;
    color: var(--gold);
    margin-bottom: 10px;
}
.section-title {
    font-family: 'Cormorant Garamond', serif !important;
    font-size: 50px !important;
    font-weight: 700 !important;
    color: var(--white) !important;
    line-height: 1.1 !important;
    margin: 0 0 24px !important;
}
.section-body {
    font-size: 18px;
    line-height: 1.8;
    color: var(--text-dim);
    max-width: 520px;
}

/* ── FEATURE LIST ──────────────────────────── */
.feature-list { list-style: none; padding: 0; margin: 0; }
.feature-list li {
    display: flex;
    align-items: flex-start;
    gap: 14px;
    padding: 16px 0;
    border-bottom: 1px solid rgba(255,255,255,0.05);
    font-size: 17px;
    color: var(--text);
    line-height: 1.5;
}
.feature-list li:last-child { border-bottom: none; }
.fi-icon {
    width: 30px; height: 30px;
    background: rgba(201,168,76,0.1);
    border: 1px solid rgba(201,168,76,0.25);
    border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-size: 14px;
    flex-shrink: 0;
    margin-top: 1px;
}

/* ── STAT CARDS ────────────────────────────── */
.stat-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 16px;
    margin-top: 32px;
}
.stat-card {
    background: var(--dark-3);
    border: 1px solid rgba(201,168,76,0.12);
    border-radius: var(--radius);
    padding: 24px 20px;
    text-align: center;
}
.stat-number {
    font-family: 'Cormorant Garamond', serif;
    font-size: 44px;
    font-weight: 700;
    color: var(--gold);
    line-height: 1;
    display: block;
}
.stat-label {
    font-size: 13px;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: var(--text-dim);
    margin-top: 8px;
    display: block;
}

/* ── GALLERY ───────────────────────────────── */
.gallery-label {
    font-size: 13px;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: var(--text-dim);
    margin-top: 10px;
    text-align: center;
}
[data-testid="stImage"] img {
    border-radius: var(--radius) !important;
    border: 1px solid rgba(201,168,76,0.12) !important;
    transition: transform 0.3s ease, border-color 0.3s ease !important;
}
[data-testid="stImage"] img:hover {
    border-color: rgba(201,168,76,0.45) !important;
    transform: scale(1.015) !important;
}
[data-testid="stCaptionContainer"] p {
    color: var(--text-dim) !important;
    font-size: 14px !important;
    letter-spacing: 1.5px !important;
    text-transform: uppercase !important;
    text-align: center !important;
}

/* ── CALCULATOR ────────────────────────────── */
.calc-card {
    background: var(--dark-3);
    border: 1px solid rgba(201,168,76,0.15);
    border-radius: var(--radius);
    padding: 32px;
}
.calc-result {
    background: linear-gradient(135deg, rgba(201,168,76,0.08), rgba(201,168,76,0.03));
    border: 1px solid rgba(201,168,76,0.2);
    border-radius: var(--radius);
    padding: 24px;
    margin-top: 20px;
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 20px;
}
.calc-result-item {}
.calc-result-value {
    font-family: 'Cormorant Garamond', serif;
    font-size: 42px;
    font-weight: 700;
    color: var(--gold);
    line-height: 1;
}
.calc-result-label {
    font-size: 13px;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: var(--text-dim);
    margin-top: 6px;
}
.bonus-chip {
    display: inline-block;
    background: rgba(201,168,76,0.15);
    border: 1px solid rgba(201,168,76,0.3);
    color: var(--gold);
    font-size: 14px;
    font-weight: 600;
    padding: 4px 12px;
    border-radius: 20px;
    margin-top: 6px;
}

/* ── FORM INPUTS ───────────────────────────── */
div[data-testid="stWidgetLabel"] p,
.stTextInput label p,
.stTextArea label p,
.stNumberInput label p {
    font-size: 13px !important;
    font-weight: 600 !important;
    letter-spacing: 2px !important;
    text-transform: uppercase !important;
    color: var(--text-dim) !important;
    margin-bottom: 6px !important;
}
.stTextInput input,
.stTextArea textarea,
.stNumberInput input {
    background: var(--dark-4) !important;
    border: 1px solid rgba(201,168,76,0.15) !important;
    border-radius: 6px !important;
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 17px !important;
    padding: 14px 16px !important;
    transition: border-color 0.2s !important;
}
.stTextInput input:focus,
.stTextArea textarea:focus,
.stNumberInput input:focus {
    border-color: rgba(201,168,76,0.5) !important;
    box-shadow: 0 0 0 2px rgba(201,168,76,0.08) !important;
}
.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #7A8099 !important;
    opacity: 1 !important;
}

/* ── BUTTONS ───────────────────────────────── */
.stButton > button,
.stLinkButton > a {
    width: 100% !important;
    background: linear-gradient(135deg, #C9A84C, #8A6B28) !important;
    color: #000 !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 14px !important;
    font-weight: 700 !important;
    letter-spacing: 2px !important;
    text-transform: uppercase !important;
    border: none !important;
    border-radius: 6px !important;
    padding: 14px 24px !important;
    transition: opacity 0.2s, transform 0.15s !important;
    text-decoration: none !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
}
.stButton > button:hover,
.stLinkButton > a:hover {
    opacity: 0.9 !important;
    transform: translateY(-1px) !important;
    color: #000 !important;
}
.stButton > button * {
    color: #000 !important;
    -webkit-text-fill-color: #000 !important;
}

/* ── METRICS ───────────────────────────────── */
div[data-testid="stMetric"],
div[data-testid="stMetric"] * {
    color: var(--white) !important;
    -webkit-text-fill-color: var(--white) !important;
}
div[data-testid="stMetricValue"] {
    font-family: 'Cormorant Garamond', serif !important;
    font-size: 28px !important;
    color: var(--gold) !important;
    -webkit-text-fill-color: var(--gold) !important;
}

/* ── FOOTER ────────────────────────────────── */
.footer-wrap {
    background: var(--dark-2);
    border-top: 1px solid rgba(201,168,76,0.15);
    padding: 40px 60px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 20px;
    margin-top: 60px;
}
.footer-brand {
    font-family: 'Cormorant Garamond', serif;
    font-size: 34px;
    font-weight: 700;
    color: var(--gold);
}
.footer-brand small {
    display: block;
    font-family: 'DM Sans', sans-serif;
    font-size: 13px;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: var(--text-dim);
    font-weight: 400;
    margin-top: 2px;
}
.footer-contact { font-size: 16px; color: var(--text-dim); line-height: 1.9; }
.footer-contact strong { color: var(--text); }
.footer-contact a { color: var(--gold); text-decoration: none; }
.footer-contact a:hover { color: var(--gold-lt); }
.footer-copy {
    font-size: 13px;
    letter-spacing: 1px;
    color: rgba(154,148,128,0.5);
    text-align: center;
    padding: 16px 60px;
    background: var(--dark);
    border-top: 1px solid rgba(255,255,255,0.04);
}

/* ── Responsive tweaks ─────────────────────── */
@media (max-width: 768px) {
    .hero { padding: 50px 20px 40px; }
    .hero h1 { font-size: 48px !important; }
    .stat-grid { grid-template-columns: 1fr 1fr; }
    .topbar, .footer-wrap { padding: 12px 20px; }
    div[data-testid="stTabs"] { padding: 0 20px; }
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# 3. TOP BAR
# ─────────────────────────────────────────────
st.markdown("""
<div class="topbar">
    <span>Galeym Terop</span>
    <div>📞 <span>0822-4760-4109</span> &nbsp;|&nbsp; 0878-4322-7158</div>
    <div>📍 Cancar, Flores — NTT</div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# 4. HERO
# ─────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-badge">✦ Tenda Profesional Terpercaya ✦</div>
    <h1>Galeym<br><em>Terop</em></h1>
    <div class="hero-sub">Jasa Sewa Tenda & Terop Hajatan</div>
    <div class="hero-price-pill">
        <div>
            <div class="price-label">Tarif Mulai Dari</div>
            Rp 250.000
        </div>
        <div style="width:1px;height:36px;background:rgba(201,168,76,0.3)"></div>
        <div>
            <div class="price-label">Per Kotak</div>
            Per Hajatan
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# PROMO BANNER
st.markdown("""
<div class="promo-banner">
    <span class="promo-badge">🎁 Promo Aktif</span>
    <span class="promo-text"><strong>Sewa 5 Kotak, Gratis 1 Kotak Tambahan!</strong> — Total dapat 6 kotak lengkap, lebih hemat & lebih luas</span>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# 5. NAVIGATION TABS
# ─────────────────────────────────────────────
tab_home, tab_detail, tab_pesan = st.tabs([
    "🏠  Beranda",
    "📐  Fasilitas & Galeri",
    "🧮  Kalkulator & Pesan"
])

# ══════════════════════════════════════════════
# TAB 1 — HOME
# ══════════════════════════════════════════════
with tab_home:
    pad_l, main_col, pad_r = st.columns([0.08, 0.84, 0.08])
    with main_col:
        col1, col2 = st.columns([1, 1.1], gap="large")

        with col1:
            st.markdown('<div class="section-eyebrow">Tentang Kami</div>', unsafe_allow_html=True)
            st.markdown('<div class="section-title">Layanan Tenda Terbaik untuk Momen Spesial Anda</div>', unsafe_allow_html=True)
            st.markdown("""
            <p class="section-body">
            Kami hadir untuk menyukseskan setiap acara Anda — mulai dari pernikahan, khitanan, 
            arisan keluarga, hingga event formal — dengan tenda yang kokoh, rapi, dan cepat dipasang.
            </p>
            """, unsafe_allow_html=True)

            features = [
                ("✦", "25 Kursi nyaman per kotak"),
                ("✦", "1 Unit penerangan lampu terang"),
                ("✦", "Terpal dinding penutup lengkap"),
                ("✦", "Pemasangan & bongkar GRATIS"),
                ("✦", "Harga tetap untuk 1, 2, atau 3 malam acara"),
            ]
            items_html = "".join([
                f'<li><span class="fi-icon">{ic}</span><span>{txt}</span></li>'
                for ic, txt in features
            ])
            st.markdown(f'<ul class="feature-list">{items_html}</ul>', unsafe_allow_html=True)

            st.markdown("""
            <div class="stat-grid">
                <div class="stat-card">
                    <span class="stat-number">5+</span>
                    <span class="stat-label">Tahun Pengalaman</span>
                </div>
                <div class="stat-card">
                    <span class="stat-number">200+</span>
                    <span class="stat-label">Acara Sukses</span>
                </div>
                <div class="stat-card">
                    <span class="stat-number">24/7</span>
                    <span class="stat-label">Siap Dihubungi</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.image(
                "foto_profil.jpeg",
                caption="Pelayanan Terop Profesional",
                use_container_width=True
            )

# ══════════════════════════════════════════════
# TAB 2 — DETAIL & GALERI
# ══════════════════════════════════════════════
with tab_detail:
    pad_l, main_col, pad_r = st.columns([0.08, 0.84, 0.08])
    with main_col:
        st.markdown('<div class="section-eyebrow">Apa yang Anda Dapatkan</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-title">Fasilitas Lengkap per 1 Kotak Terop</div>', unsafe_allow_html=True)

        fc1, fc2, fc3 = st.columns(3, gap="medium")
        cards = [
            ("🪑", "25 Kursi",         "Kursi nyaman berkualitas untuk tamu undangan Anda"),
            ("💡", "Penerangan",       "1 unit lampu terang, acara siang & malam tetap nyaman"),
            ("🏗️", "Terpal Dinding",   "Terpal dinding penutup lengkap, kokoh & rapi"),
            ("🔨", "Pasang & Bongkar", "Tim kami handle semua — Anda tinggal nikmati acara"),
            ("📅", "Harga Flat",       "1 atau 3 malam tetap harga yang sama, tanpa biaya extra"),
            ("🎁", "Bonus Kotak",      "Sewa 5 kotak, gratis 1 kotak — otomatis terhitung"),
        ]
        cols = [fc1, fc2, fc3, fc1, fc2, fc3]
        for col, (icon, title, desc) in zip(cols, cards):
            with col:
                st.markdown(f"""
                <div style="background:var(--dark-3);border:1px solid rgba(201,168,76,0.12);
                            border-radius:10px;padding:24px 20px;margin-bottom:16px;height:160px;">
                    <div style="font-size:30px;margin-bottom:10px">{icon}</div>
                    <div style="font-size:16px;font-weight:600;color:var(--gold-lt);margin-bottom:6px">{title}</div>
                    <div style="font-size:15px;color:var(--text-dim);line-height:1.6">{desc}</div>
                </div>
                """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="section-eyebrow">Galeri</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-title">Dokumentasi Pemasangan</div>', unsafe_allow_html=True)

        g1, g2, g3 = st.columns(3, gap="medium")
        gallery = [
            ("1.jpeg",
             "jasa terop kenduri"),
            ("2.jpeg",
             "Jasa terop pesta nikah"),
            ("3.jpeg",
             "Pesta sekolah"),
        ]
        for col, (url, cap) in zip([g1, g2, g3], gallery):
            with col:
                st.image(url, caption=cap, use_container_width=True)

# ══════════════════════════════════════════════
# TAB 3 — KALKULATOR & PESAN
# ══════════════════════════════════════════════
with tab_pesan:
    pad_l, main_col, pad_r = st.columns([0.08, 0.84, 0.08])
    with main_col:
        st.markdown('<div class="section-eyebrow">Estimasi Biaya & Pemesanan</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-title">Hitung & Pesan Sekarang</div>', unsafe_allow_html=True)

        col_calc, col_form = st.columns([1, 1.1], gap="large")

        # ── KIRI: Kalkulator ──────────────────────────
        with col_calc:
            st.markdown("""
            <div style="font-size:13px;letter-spacing:3px;text-transform:uppercase;
                        color:#C9A84C;margin-bottom:4px;font-weight:600">
                🧮 Kalkulator Otomatis
            </div>
            """, unsafe_allow_html=True)

            jumlah_sewa   = st.number_input("Jumlah Kotak Terop yang Disewa:", min_value=1, value=3, step=1)
            kotak_gratis  = jumlah_sewa // 5
            total_kotak   = jumlah_sewa + kotak_gratis
            total_biaya   = jumlah_sewa * 250_000
            formatted_biaya = f"Rp {total_biaya:,.0f}".replace(",", ".")

            # Hasil — pakai st.metric yang sudah terbukti jalan
            r1, r2 = st.columns(2)
            with r1:
                delta_txt = f"+{kotak_gratis} gratis 🎁" if kotak_gratis > 0 else None
                st.metric("🏠 Total Kotak Didapat", f"{total_kotak} kotak", delta=delta_txt)
            with r2:
                st.metric("💰 Total Biaya Sewa", formatted_biaya)

            st.markdown("""
            <div style="margin-top:16px;background:rgba(201,168,76,0.05);border-radius:8px;
                        padding:16px 20px;border:1px solid rgba(201,168,76,0.12)">
                <div style="font-size:12px;letter-spacing:2px;text-transform:uppercase;
                            color:#9A9480;margin-bottom:10px;font-weight:600">📋 Catatan Penting</div>
                <div style="font-size:15px;color:#9A9480;line-height:1.9">
                    ✦ Harga berlaku untuk satu hajatan<br>
                    ✦ Berlaku 1 malam hingga 3 malam<br>
                    ✦ Pemasangan &amp; bongkar sudah termasuk<br>
                    ✦ Konfirmasi ketersediaan via WhatsApp
                </div>
            </div>
            """, unsafe_allow_html=True)

        # ── KANAN: Form & Tombol ──────────────────────
        with col_form:
            st.markdown("""
            <div style="font-size:13px;letter-spacing:3px;text-transform:uppercase;
                        color:#C9A84C;margin-bottom:4px;font-weight:600">
                📝 Data Pemesanan
            </div>
            """, unsafe_allow_html=True)

            nama_pelanggan = st.text_input("Nama Anda:", placeholder="Contoh: Bapak Kristian")
            alamat_acara   = st.text_area("Alamat Lengkap Lokasi Acara:", placeholder="Contoh: Jl. Udayana No.12, Cancar, Flores", height=130)

            phone_number_wa = "6282247604109"
            ig_link = "https://www.instagram.com/galeym_terop_cancar"
            pesan_wa = (
                f"Halo Galeym Terop "
                f"Saya *{nama_pelanggan or '(belum diisi)'}* ingin memesan sewa terop.\n\n"
                f"Jumlah Kotak: {jumlah_sewa} kotak\n"
                f"Total Didapat: {total_kotak} kotak (bonus {kotak_gratis} kotak)\n"
                f"Total Biaya: {formatted_biaya}\n\n"
                f"Lokasi Acara:\n{alamat_acara or '(belum diisi)'}\n\n"
                f"Mohon konfirmasi ketersediaannya, terima kasih! "
            )
            wa_link = f"https://wa.me/{phone_number_wa}?text={urllib.parse.quote(pesan_wa)}"

            st.markdown("<br>", unsafe_allow_html=True)
            btn1, btn2 = st.columns(2, gap="small")
            with btn1:
                st.link_button("💬 Pesan via WhatsApp", wa_link, use_container_width=True)
            with btn2:
                st.link_button("📸 Instagram Kami", ig_link, use_container_width=True)

# ─────────────────────────────────────────────
# 6. FOOTER
# ─────────────────────────────────────────────
ig_link = "https://www.instagram.com/galeym_terop_cancar"
st.markdown(f"""
<div class="footer-wrap">
    <div class="footer-brand">
        Galeym Terop
        <small>Sewa Tenda & Terop Hajatan</small>
    </div>
    <div class="footer-contact">
        <strong>Telepon / WhatsApp</strong><br>
        0822-4760-4109 &nbsp;|&nbsp; 0878-4322-7158
    </div>
    <div class="footer-contact">
        <strong>Instagram Official</strong><br>
        <a href="{ig_link}" target="_blank">@galeym_terop_cancar</a>
    </div>
</div>
<div class="footer-copy">© 2025 Galeym Terop — Cancar, Flores, NTT. All rights reserved.</div>
""", unsafe_allow_html=True)