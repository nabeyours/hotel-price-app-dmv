import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import joblib
from streamlit_option_menu import option_menu

# icons from Bootstrap Icons (MIT License)
IKON = {
    'building': '<path d="M15 .5a.5.5 0 0 0-.724-.447l-8 4A.5.5 0 0 0 6 4.5v3.14L.342 9.526A.5.5 0 0 0 0 10v5.5a.5.5 0 0 0 .5.5h9a.5.5 0 0 0 .5-.5V14h1v1.5a.5.5 0 0 0 .5.5h3a.5.5 0 0 0 .5-.5zM2 11h1v1H2zm2 0h1v1H4zm-1 2v1H2v-1zm1 0h1v1H4zm9-10v1h-1V3zM8 5h1v1H8zm1 2v1H8V7zM8 9h1v1H8zm2 0h1v1h-1zm-1 2v1H8v-1zm1 0h1v1h-1zm3-2v1h-1V9zm-1 2h1v1h-1zm-2-4h1v1h-1zm3 0v1h-1V7zm-2-2v1h-1V5zm1 0h1v1h-1z"/>',
    'pintu': '<path d="M1.5 15a.5.5 0 0 0 0 1h13a.5.5 0 0 0 0-1H13V2.5A1.5 1.5 0 0 0 11.5 1H11V.5a.5.5 0 0 0-.57-.495l-7 1A.5.5 0 0 0 3 1.5V15zM11 2h.5a.5.5 0 0 1 .5.5V15h-1zm-2.5 8c-.276 0-.5-.448-.5-1s.224-1 .5-1 .5.448.5 1-.224 1-.5 1"/>',
    'kalender': '<path d="M4 .5a.5.5 0 0 0-1 0V1H2a2 2 0 0 0-2 2v1h16V3a2 2 0 0 0-2-2h-1V.5a.5.5 0 0 0-1 0V1H4zM16 14V5H0v9a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2m-3.5-7h1a.5.5 0 0 1 .5.5v1a.5.5 0 0 1-.5.5h-1a.5.5 0 0 1-.5-.5v-1a.5.5 0 0 1 .5-.5"/>',
    'uang': '<path fill-rule="evenodd" d="M11 15a4 4 0 1 0 0-8 4 4 0 0 0 0 8m5-4a5 5 0 1 1-10 0 5 5 0 0 1 10 0"/>  <path d="M9.438 11.944c.047.596.518 1.06 1.363 1.116v.44h.375v-.443c.875-.061 1.386-.529 1.386-1.207 0-.618-.39-.936-1.09-1.1l-.296-.07v-1.2c.376.043.614.248.671.532h.658c-.047-.575-.54-1.024-1.329-1.073V8.5h-.375v.45c-.747.073-1.255.522-1.255 1.158 0 .562.378.92 1.007 1.066l.248.061v1.272c-.384-.058-.639-.27-.696-.563h-.668zm1.36-1.354c-.369-.085-.569-.26-.569-.522 0-.294.216-.514.572-.578v1.1zm.432.746c.449.104.655.272.655.569 0 .339-.257.571-.709.614v-1.195z"/>  <path d="M1 0a1 1 0 0 0-1 1v8a1 1 0 0 0 1 1h4.083q.088-.517.258-1H3a2 2 0 0 0-2-2V3a2 2 0 0 0 2-2h10a2 2 0 0 0 2 2v3.528c.38.34.717.728 1 1.154V1a1 1 0 0 0-1-1z"/>  <path d="M9.998 5.083 10 5a2 2 0 1 0-3.132 1.65 6 6 0 0 1 3.13-1.567"/>',
    'grafik': '<path fill-rule="evenodd" d="M0 0h1v15h15v1H0zm10 3.5a.5.5 0 0 1 .5-.5h4a.5.5 0 0 1 .5.5v4a.5.5 0 0 1-1 0V4.9l-3.613 4.417a.5.5 0 0 1-.74.037L7.06 6.767l-3.656 5.027a.5.5 0 0 1-.808-.588l4-5.5a.5.5 0 0 1 .758-.06l2.609 2.61L13.445 4H10.5a.5.5 0 0 1-.5-.5"/>',
    'tamu': '<path d="M7 14s-1 0-1-1 1-4 5-4 5 3 5 4-1 1-1 1zm4-6a3 3 0 1 0 0-6 3 3 0 0 0 0 6m-5.784 6A2.24 2.24 0 0 1 5 13c0-1.355.68-2.75 1.936-3.72A6.3 6.3 0 0 0 5 9c-4 0-5 3-5 4s1 1 1 1zM4.5 8a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5"/>',
    'malam': '<path d="M6 .278a.77.77 0 0 1 .08.858 7.2 7.2 0 0 0-.878 3.46c0 4.021 3.278 7.277 7.318 7.277q.792-.001 1.533-.16a.79.79 0 0 1 .81.316.73.73 0 0 1-.031.893A8.35 8.35 0 0 1 8.344 16C3.734 16 0 12.286 0 7.71 0 4.266 2.114 1.312 5.124.06A.75.75 0 0 1 6 .278"/>  <path d="M10.794 3.148a.217.217 0 0 1 .412 0l.387 1.162c.173.518.579.924 1.097 1.097l1.162.387a.217.217 0 0 1 0 .412l-1.162.387a1.73 1.73 0 0 0-1.097 1.097l-.387 1.162a.217.217 0 0 1-.412 0l-.387-1.162A1.73 1.73 0 0 0 9.31 6.593l-1.162-.387a.217.217 0 0 1 0-.412l1.162-.387a1.73 1.73 0 0 0 1.097-1.097zM13.863.099a.145.145 0 0 1 .274 0l.258.774c.115.346.386.617.732.732l.774.258a.145.145 0 0 1 0 .274l-.774.258a1.16 1.16 0 0 0-.732.732l-.258.774a.145.145 0 0 1-.274 0l-.258-.774a1.16 1.16 0 0 0-.732-.732l-.774-.258a.145.145 0 0 1 0-.274l.774-.258c.346-.115.617-.386.732-.732z"/>',
    'piala': '<path d="M2.5.5A.5.5 0 0 1 3 0h10a.5.5 0 0 1 .5.5q0 .807-.034 1.536a3 3 0 1 1-1.133 5.89c-.79 1.865-1.878 2.777-2.833 3.011v2.173l1.425.356c.194.048.377.135.537.255L13.3 15.1a.5.5 0 0 1-.3.9H3a.5.5 0 0 1-.3-.9l1.838-1.379c.16-.12.343-.207.537-.255L6.5 13.11v-2.173c-.955-.234-2.043-1.146-2.833-3.012a3 3 0 1 1-1.132-5.89A33 33 0 0 1 2.5.5m.099 2.54a2 2 0 0 0 .72 3.935c-.333-1.05-.588-2.346-.72-3.935m10.083 3.935a2 2 0 0 0 .72-3.935c-.133 1.59-.388 2.885-.72 3.935"/>',
    'target': '<path d="M8 15A7 7 0 1 1 8 1a7 7 0 0 1 0 14m0 1A8 8 0 1 0 8 0a8 8 0 0 0 0 16"/>  <path d="M8 13A5 5 0 1 1 8 3a5 5 0 0 1 0 10m0 1A6 6 0 1 0 8 2a6 6 0 0 0 0 12"/>  <path d="M8 11a3 3 0 1 1 0-6 3 3 0 0 1 0 6m0 1a4 4 0 1 0 0-8 4 4 0 0 0 0 8"/>  <path d="M9.5 8a1.5 1.5 0 1 1-3 0 1.5 1.5 0 0 1 3 0"/>',
    'tag': '<path d="M2 1a1 1 0 0 0-1 1v4.586a1 1 0 0 0 .293.707l7 7a1 1 0 0 0 1.414 0l4.586-4.586a1 1 0 0 0 0-1.414l-7-7A1 1 0 0 0 6.586 1zm4 3.5a1.5 1.5 0 1 1-3 0 1.5 1.5 0 0 1 3 0"/>',
    'data': '<path d="M6.5 0A1.5 1.5 0 0 0 5 1.5v1A1.5 1.5 0 0 0 6.5 4h3A1.5 1.5 0 0 0 11 2.5v-1A1.5 1.5 0 0 0 9.5 0zm3 1a.5.5 0 0 1 .5.5v1a.5.5 0 0 1-.5.5h-3a.5.5 0 0 1-.5-.5v-1a.5.5 0 0 1 .5-.5z"/>  <path d="M4 1.5H3a2 2 0 0 0-2 2V14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V3.5a2 2 0 0 0-2-2h-1v1A2.5 2.5 0 0 1 9.5 5h-3A2.5 2.5 0 0 1 4 2.5zM10 8a1 1 0 1 1 2 0v5a1 1 0 1 1-2 0zm-6 4a1 1 0 1 1 2 0v1a1 1 0 1 1-2 0zm4-3a1 1 0 0 1 1 1v3a1 1 0 1 1-2 0v-3a1 1 0 0 1 1-1"/>',
}

# ================= KONFIGURASI HALAMAN =================
st.set_page_config(page_title='Hotel Room Price Prediction', layout='wide')

UNGU = '#696CFF'
UNGU_MUDA = '#E7E7FF'
HIJAU = '#71DD37'
BIRU = '#03C3EC'
KUNING = '#FFAB00'
MERAH = '#FF3E1D'
ABU = '#8592A3'
TEKS = '#566A7F'
JUDUL = '#384551'
GARIS = '#D9DEE3'
PALET = [UNGU, BIRU, HIJAU, KUNING, MERAH, ABU, '#A5A7FF']


def ikon(nama, warna=UNGU, ukuran=20):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{ukuran}" height="{ukuran}" '
            f'fill="{warna}" viewBox="0 0 16 16">{IKON[nama]}</svg>')


st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Public+Sans:wght@400;500;600;700&display=swap');

html, body, .stApp, .stMarkdown, p, label, input, button, textarea {{
    font-family: 'Public Sans', Arial, sans-serif !important;
}}
.stApp {{ background-color: #F5F5F9; }}
header[data-testid="stHeader"] {{ background: transparent; }}
.block-container {{ padding-top: 2rem; padding-bottom: 2.5rem; max-width: 1320px; }}
h1, h2, h3, h4 {{ color: {JUDUL} !important; font-weight: 600 !important; }}
p, label {{ color: {TEKS}; }}

/* ---------- sidebar ---------- */
section[data-testid="stSidebar"] {{
    background-color: #FFFFFF;
    box-shadow: 0 2px 6px rgba(67, 89, 113, 0.12);
    border-right: none;
}}

/* ---------- card ---------- */
div[class*="st-key-card"] {{
    background-color: #FFFFFF;
    border: none !important;
    border-radius: 10px;
    box-shadow: 0 2px 6px rgba(67, 89, 113, 0.12);
    padding: 16px 20px;
}}
.judul-card {{ color: {JUDUL}; font-weight: 600; font-size: 16px; margin: 0; }}
.sub-card {{ color: #A1ACB8; font-size: 13px; margin: 2px 0 6px 0; }}

/* ---------- header halaman ---------- */
.kepala {{ margin-bottom: 18px; }}
.kepala .jejak {{ color: #A1ACB8; font-size: 14px; margin: 0; }}
.kepala h2 {{ margin: 2px 0 4px 0; font-size: 26px; }}
.kepala p {{ margin: 0; font-size: 15px; }}

/* ---------- kartu statistik ---------- */
.stat {{
    background: #FFFFFF; border-radius: 10px;
    box-shadow: 0 2px 6px rgba(67, 89, 113, 0.12);
    padding: 20px 22px; height: 100%;
}}
.stat .atas {{ display: flex; justify-content: space-between; align-items: flex-start; }}
.stat .kotak-ikon {{
    width: 42px; height: 42px; border-radius: 8px;
    display: flex; align-items: center; justify-content: center;
}}
.stat .label {{ color: {TEKS}; font-size: 14px; margin: 14px 0 0 0; }}
.stat .nilai {{ color: {JUDUL}; font-size: 24px; font-weight: 600; margin: 2px 0 0 0; }}
.stat .ket {{ font-size: 13px; margin: 4px 0 0 0; }}

/* ---------- banner dan tombol navigasi ---------- */
.judul-banner {{ color: {UNGU} !important; margin: 4px 0 2px 0 !important; font-size: 22px !important; }}
.sub-banner {{ color: #A1ACB8; font-size: 14px; margin: 0 0 6px 0; }}
div[class*="st-key-nav_"] button {{
    background-color: #F5F5F9; border: 1px solid transparent; border-radius: 10px;
    min-height: 72px; padding: 12px 16px; justify-content: flex-start;
    transition: all 0.2s ease;
}}
div[class*="st-key-nav_"] button p {{ color: {JUDUL}; font-size: 15px; font-weight: 600; margin: 0; }}
div[class*="st-key-nav_"] button span[data-testid="stIconMaterial"] {{
    color: {UNGU}; background: #FFFFFF; border-radius: 8px; padding: 8px; font-size: 22px; margin-right: 8px;
}}
div[class*="st-key-nav_"] button:hover {{
    background-color: {UNGU}; border-color: {UNGU}; box-shadow: 0 4px 12px rgba(105, 108, 255, 0.35);
    transform: translateY(-2px);
}}
div[class*="st-key-nav_"] button:hover p {{ color: #FFFFFF; }}

/* ---------- input bergaya sneat ---------- */
div[data-baseweb="select"] > div, div[data-testid="stNumberInputContainer"], div[data-baseweb="input"] {{
    background-color: #FFFFFF !important;
    border: 1px solid {GARIS} !important;
    border-radius: 6px !important;
}}
div[data-baseweb="select"] > div:focus-within, div[data-testid="stNumberInputContainer"]:focus-within {{
    border-color: {UNGU} !important;
    box-shadow: 0 0 0 2px rgba(105, 108, 255, 0.15) !important;
}}
div[data-testid="stNumberInputContainer"] input, div[data-baseweb="input"] input {{ background-color: #FFFFFF !important; }}
div[data-testid="stNumberInput"] button {{ background-color: #FFFFFF !important; border: none !important; color: {TEKS} !important; }}
div[data-testid="stNumberInput"] button:hover {{ background-color: {UNGU_MUDA} !important; color: {UNGU} !important; }}
label[data-testid="stWidgetLabel"] p {{ font-size: 13px; font-weight: 500; color: {TEKS}; }}

/* pilihan berbentuk tombol (pills) */
button[data-variant="pills"] {{
    background-color: #FFFFFF !important; border: 1px solid {GARIS} !important; color: {TEKS} !important;
    border-radius: 6px !important; padding: 6px 14px !important;
}}
button[data-variant="pills"] p {{ color: {TEKS} !important; }}
button[data-variant="pills"]:hover {{ border-color: {UNGU} !important; }}
button[data-variant="pills"]:hover p {{ color: {UNGU} !important; }}
button[data-variant="pills"][aria-checked="true"] {{
    background-color: {UNGU} !important; border-color: {UNGU} !important;
    box-shadow: 0 2px 4px rgba(105, 108, 255, 0.4);
}}
button[data-variant="pills"][aria-checked="true"] p {{ color: #FFFFFF !important; }}

/* slider: warna bawaan merah diubah jadi ungu */
div[data-testid="stSlider"] > div > div {{ filter: hue-rotate(262deg) saturate(1.5) brightness(1.3); }}
div[data-testid="stSliderThumbValue"], div[data-testid="stSliderThumbValue"] * {{ color: #3A3A3A !important; font-weight: 600; }}
div[data-testid="stSliderTickBar"] * {{ color: #6A6A6A !important; }}

/* langkah pada form */
.langkah {{ display: flex; align-items: center; gap: 12px; margin-bottom: 8px; }}
.langkah .no {{
    width: 32px; height: 32px; border-radius: 6px; background: {UNGU_MUDA}; color: {UNGU};
    display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 15px;
}}
.langkah .teks p {{ margin: 0; }}
.langkah .teks .a {{ color: {JUDUL}; font-weight: 600; font-size: 15px; }}
.langkah .teks .b {{ color: #A1ACB8; font-size: 13px; }}

/* panel hasil estimasi */
.panel-hasil {{
    background: linear-gradient(140deg, {UNGU} 0%, #8E90FF 100%);
    border-radius: 10px; box-shadow: 0 4px 14px rgba(105, 108, 255, 0.35);
    padding: 24px 26px; color: #FFFFFF;
}}
.panel-hasil .k {{ color: rgba(255,255,255,0.85); font-size: 14px; margin: 0; }}
.panel-hasil .harga {{ color: #FFFFFF; font-size: 40px; font-weight: 700; margin: 4px 0 0 0; line-height: 1.1; }}
.panel-hasil .per {{ color: rgba(255,255,255,0.85); font-size: 13px; margin: 2px 0 0 0; }}
.panel-hasil .pisah {{ border-top: 1px solid rgba(255,255,255,0.25); margin: 18px 0 14px 0; }}
.panel-hasil .baris {{ display: flex; justify-content: space-between; margin: 6px 0; font-size: 14px; }}
.panel-hasil .baris span {{ color: rgba(255,255,255,0.85); }}
.panel-hasil .baris b {{ color: #FFFFFF; }}

.ringkas {{ background: #FFFFFF; border-radius: 10px; box-shadow: 0 2px 6px rgba(67, 89, 113, 0.12);
           padding: 18px 22px; margin-top: 16px; }}
.ringkas .judul-card {{ margin-bottom: 8px; }}
.ringkas .item {{ display: flex; align-items: flex-start; gap: 12px; padding: 9px 0; border-bottom: 1px dashed #ECEEF1; }}
.ringkas .item:last-child {{ border-bottom: none; }}
.ringkas .item .kotak {{ flex-shrink: 0; width: 34px; height: 34px; border-radius: 6px; display: flex; align-items: center; justify-content: center; }}
.ringkas .item .t1 {{ color: #A1ACB8; font-size: 12px; margin: 0; }}
.ringkas .item .t2 {{ color: {JUDUL}; font-size: 14px; font-weight: 600; margin: 0; }}

.catatan {{ font-family: 'Public Sans', Arial, sans-serif; line-height: 1.6; background: #FFFFFF; border-left: 4px solid {UNGU}; border-radius: 6px;
           box-shadow: 0 2px 6px rgba(67, 89, 113, 0.12); padding: 14px 18px; margin-top: 16px; font-size: 13px; color: {TEKS}; }}
</style>
""", unsafe_allow_html=True)


# ================= LOAD DATA DAN MODEL =================
@st.cache_data
def load_data():
    data = pd.read_csv('data_bersih.csv')
    hasil_eval = pd.read_csv('hasil_eval.csv')
    importance = pd.read_csv('importance.csv')
    return data, hasil_eval, importance

@st.cache_resource
def load_model():
    model = joblib.load('model_rf.pkl')
    kolom_model = joblib.load('kolom_model.pkl')
    return model, kolom_model

data, hasil_eval, importance = load_data()
model, kolom_model = load_model()
target = 'avg_price_per_room'
NAMA_BULAN = ['January', 'February', 'March', 'April', 'May', 'June', 'July',
              'August', 'September', 'October', 'November', 'December']
BULAN_SINGKAT = [b[:3] for b in NAMA_BULAN]
NAMA_SEGMEN = {'Online': 'Online', 'Offline': 'Offline', 'Corporate': 'Corporate',
               'Aviation': 'Aviation', 'Complementary': 'Complementary'}
NAMA_MEAL = {'Not Selected': 'No Meal Plan', 'Meal Plan 1': 'Meal Plan 1', 'Meal Plan 2': 'Meal Plan 2', 'Meal Plan 3': 'Meal Plan 3'}


# ================= FUNGSI BANTUAN =================
def euro(x):
    return f'€{x:,.2f}'

def angka(x, desimal=3):
    return f'{x:.{desimal}f}'

def kepala(jejak, judul, deskripsi):
    st.markdown(f'<div class="kepala"><p class="jejak">Hotel Room Price Prediction / {jejak}</p>'
                f'<h2>{judul}</h2><p>{deskripsi}</p></div>', unsafe_allow_html=True)

def kartu_stat(nama_ikon, warna, label, nilai, ket='', warna_ket=TEKS):
    st.markdown(f"""
    <div class="stat">
        <div class="atas"><div class="kotak-ikon" style="background-color:{warna}22;">{ikon(nama_ikon, warna)}</div></div>
        <p class="label">{label}</p>
        <p class="nilai">{nilai}</p>
        <p class="ket" style="color:{warna_ket};">{ket}</p>
    </div>
    """, unsafe_allow_html=True)

def judul_card(judul, sub=''):
    st.markdown(f'<p class="judul-card">{judul}</p><p class="sub-card">{sub}</p>', unsafe_allow_html=True)

def langkah(no, judul, sub):
    st.markdown(f'<div class="langkah"><div class="no">{no}</div><div class="teks">'
                f'<p class="a">{judul}</p><p class="b">{sub}</p></div></div>', unsafe_allow_html=True)

def rapikan(fig, tinggi=320):
    fig.update_layout(
        height=tinggi, margin=dict(l=10, r=10, t=10, b=10),
        paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family='Public Sans, Arial, sans-serif', color=TEKS, size=12),
        legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='right', x=1, title=''),
        title=None, hoverlabel=dict(bgcolor='#FFFFFF', font_size=12, font_family='Public Sans, Arial'),
    )
    fig.update_xaxes(showgrid=False, linecolor='#E4E6E8')
    fig.update_yaxes(gridcolor='#ECEEF1', zeroline=False)
    return fig

def tampilkan(fig):
    st.plotly_chart(fig, width='stretch', config={'displayModeBar': False})

ILUSTRASI_HOTEL = f"""
<svg width="270" height="170" viewBox="0 0 270 170" xmlns="http://www.w3.org/2000/svg">
  <rect x="0" y="164" width="270" height="6" rx="3" fill="#ECEEF1"/>
  <rect x="58" y="22" width="150" height="142" rx="4" fill="{UNGU}"/>
  <rect x="58" y="22" width="150" height="14" rx="4" fill="#5F61E6"/>
  <rect x="98" y="6" width="70" height="22" rx="4" fill="{JUDUL}"/>
  <text x="133" y="22" text-anchor="middle" font-family="Arial" font-size="12" font-weight="700" fill="#FFFFFF" letter-spacing="3">HOTEL</text>
  {''.join(f'<rect x="{72 + c*32}" y="{46 + r*24}" width="20" height="14" rx="2" fill="{"#FFFFFF" if (r + c) % 3 else "#FFE7A8"}" opacity="0.92"/>' for r in range(4) for c in range(4))}
  <rect x="110" y="138" width="46" height="26" rx="2" fill="#FFFFFF"/>
  <rect x="132" y="138" width="2" height="26" fill="{UNGU_MUDA}"/>
  <path d="M102 138 L164 138 L158 130 L108 130 Z" fill="{KUNING}"/>
  <rect x="20" y="116" width="38" height="48" rx="3" fill="#A5A7FF"/>
  {''.join(f'<rect x="{26 + c*14}" y="{124 + r*14}" width="9" height="8" rx="1" fill="#FFFFFF" opacity="0.9"/>' for r in range(2) for c in range(2))}
  <rect x="208" y="104" width="40" height="60" rx="3" fill="#A5A7FF"/>
  {''.join(f'<rect x="{215 + c*14}" y="{112 + r*14}" width="9" height="8" rx="1" fill="#FFFFFF" opacity="0.9"/>' for r in range(3) for c in range(2))}
  <circle cx="12" cy="146" r="10" fill="{HIJAU}"/><rect x="11" y="152" width="2" height="12" fill="#5A9E2F"/>
  <circle cx="258" cy="144" r="10" fill="{HIJAU}"/><rect x="257" y="150" width="2" height="14" fill="#5A9E2F"/>
</svg>
"""


# ================= SIDEBAR =================
MENU = ['Overview', 'Price Analysis', 'Model Performance', 'Rate Estimator']

def pilih_menu(nomor):
    st.session_state['pindah'] = nomor

with st.sidebar:
    st.markdown(f"""
    <div style="display:flex; align-items:center; gap:10px; padding:6px 4px 20px 4px;">
        <div style="background:{UNGU}; min-width:38px; height:38px; border-radius:8px;
                    display:flex; align-items:center; justify-content:center;">{ikon('building', '#FFFFFF', 20)}</div>
        <div>
            <p style="font-size:16px; font-weight:700; color:{JUDUL}; margin:0; line-height:1.25;">Hotel Room Price Prediction</p>
            <p style="font-size:12px; color:#A1ACB8; margin:0;">Analytics Dashboard</p>
        </div>
    </div>
    <p style="font-size:11px; color:#A1ACB8; letter-spacing:1px; margin:0 0 6px 8px;">MENU</p>
    """, unsafe_allow_html=True)

    pindah = st.session_state.pop('pindah', None)
    menu = option_menu(
        menu_title=None,
        options=MENU,
        manual_select=pindah,
        key='menu_utama',
        icons=['grid-1x2', 'bar-chart-line', 'cpu', 'calculator'],
        default_index=0,
        styles={
            'container': {'padding': '0', 'background-color': '#FFFFFF'},
            'icon': {'color': TEKS, 'font-size': '17px'},
            'nav-link': {'font-size': '15px', 'color': TEKS, 'margin': '3px 0', 'padding': '10px 14px',
                         'border-radius': '6px', '--hover-color': '#F5F5F9'},
            'nav-link-selected': {'background-color': UNGU_MUDA, 'color': UNGU, 'font-weight': '600'},
        }
    )
    if pindah is not None:
        menu = MENU[pindah]


# ================= HALAMAN OVERVIEW =================
if menu == 'Overview':
    terbaik = hasil_eval.loc[hasil_eval['R2 Test'].idxmax()]
    jumlah = f"{len(data):,}"
    with st.container(border=True, key='card_banner'):
        kiri, kanan = st.columns([5, 2], vertical_alignment='bottom')
        with kiri:
            st.markdown('<h3 class="judul-banner">Hotel Room Price Pattern Analysis</h3>'
                        '<p class="sub-banner">Choose a menu to start exploring</p>', unsafe_allow_html=True)
            n1, n2, n3 = st.columns(3)
            with n1:
                st.button('Price Analysis', key='nav_1', icon=':material/bar_chart:',
                          on_click=pilih_menu, args=(1,), width='stretch')
            with n2:
                st.button('Model Performance', key='nav_2', icon=':material/memory:',
                          on_click=pilih_menu, args=(2,), width='stretch')
            with n3:
                st.button('Rate Estimator', key='nav_3', icon=':material/calculate:',
                          on_click=pilih_menu, args=(3,), width='stretch')
        with kanan:
            st.markdown(f'<div style="text-align:right;">{ILUSTRASI_HOTEL}</div>', unsafe_allow_html=True)
    st.write('')

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        kartu_stat('data', UNGU, 'Total Reservations', jumlah, 'after data preprocessing')
    with c2:
        kartu_stat('uang', HIJAU, 'Average Room Rate', euro(data[target].mean()), 'per room per night')
    with c3:
        kartu_stat('malam', BIRU, 'Average Length of Stay',
                   f"{(data['no_of_weekend_nights'] + data['no_of_week_nights']).mean():.1f} nights",
                   'weekend and weekday nights')
    with c4:
        kartu_stat('piala', KUNING, 'Best Model R²', angka(terbaik['R2 Test']), terbaik['Model'], HIJAU)
    st.write('')

    col1, col2 = st.columns([2, 1])
    with col1:
        with st.container(border=True, key='card_bulan'):
            judul_card('Monthly Rate Trend', 'Average room rate by arrival month')
            bulan = data.groupby('arrival_month')[target].mean().reset_index()
            bulan['Month'] = [BULAN_SINGKAT[b - 1] for b in bulan['arrival_month']]
            fig = go.Figure(go.Scatter(x=bulan['Month'], y=bulan[target], mode='lines+markers',
                                       line=dict(color=UNGU, width=3, shape='spline'),
                                       marker=dict(size=7, color='white', line=dict(color=UNGU, width=2)),
                                       fill='tozeroy', fillcolor='rgba(105,108,255,0.10)',
                                       hovertemplate='%{x}: €%{y:.2f}<extra></extra>'))
            fig = rapikan(fig)
            fig.update_yaxes(range=[bulan[target].min() * 0.85, bulan[target].max() * 1.05], title='Rate (€)')
            tampilkan(fig)
    with col2:
        with st.container(border=True, key='card_segmen'):
            judul_card('Market Segment', 'Share of reservation sources')
            seg = data['market_segment_type'].map(NAMA_SEGMEN).value_counts().reset_index()
            seg.columns = ['Segment', 'Count']
            fig = go.Figure(go.Pie(labels=seg['Segment'], values=seg['Count'], hole=0.68,
                                   marker=dict(colors=PALET, line=dict(color='#FFFFFF', width=2)),
                                   textinfo='none', hovertemplate='%{label}: %{value} (%{percent})<extra></extra>'))
            fig = rapikan(fig)
            fig.update_layout(showlegend=True, legend=dict(orientation='h', x=0.5, xanchor='center', y=-0.12, yanchor='top'),
                              annotations=[dict(text=f"<b>{seg['Count'].iloc[0] / seg['Count'].sum() * 100:.0f}%</b><br>{seg['Segment'].iloc[0]}",
                                                showarrow=False, font=dict(size=16, color=JUDUL))])
            tampilkan(fig)

    col1, col2 = st.columns([1, 2])
    with col1:
        with st.container(border=True, key='card_kamar'):
            judul_card('Most Booked Room Types', 'Number of reservations per room type')
            kamar = data['room_type_reserved'].value_counts().sort_index().reset_index()
            kamar.columns = ['Type', 'Count']
            kamar['Type'] = kamar['Type'].str.replace('Room_Type ', 'Room Type ')
            fig = px.bar(kamar.sort_values('Count'), x='Count', y='Type', orientation='h',
                         color_discrete_sequence=[UNGU], text='Count')
            fig = rapikan(fig, 300)
            fig.update_traces(textposition='outside', cliponaxis=False)
            fig.update_xaxes(title='', showticklabels=False)
            fig.update_yaxes(title='', gridcolor='rgba(0,0,0,0)')
            tampilkan(fig)
    with col2:
        with st.container(border=True, key='card_variabel'):
            judul_card('Research Variables', '1 target variable and 10 predictor variables')
            tabel_var = pd.DataFrame({
                'Variable': ['avg_price_per_room', 'room_type_reserved', 'type_of_meal_plan', 'market_segment_type',
                             'no_of_adults', 'no_of_children', 'no_of_weekend_nights', 'no_of_week_nights',
                             'lead_time', 'arrival_month', 'arrival_year'],
                'Role': ['Target'] + ['Predictor'] * 10,
                'Description': ['Average room price per night (euro)', 'Type of room reserved',
                                'Selected meal plan', 'Market segment of the booking', 'Number of adults',
                                'Number of children', 'Number of weekend nights', 'Number of weekday nights',
                                'Days between booking and arrival', 'Month of arrival', 'Year of arrival']
            })
            st.dataframe(tabel_var, width='stretch', hide_index=True, height=300)


# ================= HALAMAN PRICE ANALYSIS =================
elif menu == 'Price Analysis':
    kepala('Price Analysis', 'Room Price Analysis', 'Room rate patterns based on reservation characteristics.')

    col1, col2 = st.columns(2)
    with col1:
        with st.container(border=True, key='card_distribusi'):
            judul_card('Room Rate Distribution', 'Spread of average room price per night')
            fig = px.histogram(data, x=target, nbins=40, color_discrete_sequence=[UNGU])
            fig = rapikan(fig)
            fig.update_layout(bargap=0.08)
            fig.update_traces(hovertemplate='€%{x}: %{y} reservations<extra></extra>')
            fig.update_xaxes(title='Rate (€)')
            fig.update_yaxes(title='Number of reservations')
            tampilkan(fig)
    with col2:
        with st.container(border=True, key='card_tahun'):
            judul_card('Rate by Year and Month', 'Comparison of 2017 and 2018 rate patterns')
            bulan = data.groupby(['arrival_year', 'arrival_month'])[target].mean().reset_index()
            bulan['Year'] = bulan['arrival_year'].astype(str)
            bulan['Month'] = [BULAN_SINGKAT[b - 1] for b in bulan['arrival_month']]
            fig = px.line(bulan, x='Month', y=target, color='Year', markers=True,
                          color_discrete_sequence=[BIRU, UNGU], category_orders={'Month': BULAN_SINGKAT})
            fig = rapikan(fig)
            fig.update_traces(line=dict(width=3))
            fig.update_yaxes(title='Rate (€)')
            fig.update_xaxes(title='')
            tampilkan(fig)

    with st.container(border=True, key='card_kategori'):
        judul_card('Rate by Category', 'Select a category to compare room rates')
        label_kat = {'Room Type': 'room_type_reserved', 'Meal Plan': 'type_of_meal_plan',
                     'Market Segment': 'market_segment_type'}
        pilih = st.pills('Category', list(label_kat.keys()), default='Room Type',
                         label_visibility='collapsed', key='pilih_kategori')
        pilih = pilih or 'Room Type'
        kolom = label_kat[pilih]

        tampil = data[[kolom, target]].copy()
        if kolom == 'room_type_reserved':
            tampil['Category'] = tampil[kolom].str.replace('Room_Type ', 'Room Type ')
        elif kolom == 'type_of_meal_plan':
            tampil['Category'] = tampil[kolom].map(NAMA_MEAL)
        else:
            tampil['Category'] = tampil[kolom].map(NAMA_SEGMEN)
        urutan = sorted(tampil['Category'].unique())

        c1, c2 = st.columns(2)
        with c1:
            fig = px.box(tampil, x='Category', y=target, category_orders={'Category': urutan},
                         color_discrete_sequence=[UNGU])
            fig = rapikan(fig)
            fig.update_xaxes(title='')
            fig.update_yaxes(title='Rate (€)')
            tampilkan(fig)
        with c2:
            rata = tampil.groupby('Category')[target].mean().reset_index()
            fig = px.bar(rata, x='Category', y=target, text_auto='.1f', category_orders={'Category': urutan},
                         color_discrete_sequence=[UNGU])
            fig = rapikan(fig)
            fig.update_traces(textposition='outside', cliponaxis=False)
            fig.update_xaxes(title='')
            fig.update_yaxes(title='Average rate (€)', range=[0, rata[target].max() * 1.15])
            tampilkan(fig)

    col1, col2 = st.columns(2)
    with col1:
        with st.container(border=True, key='card_dewasa'):
            judul_card('Rate by Number of Adults', 'Average room rate')
            dewasa = data.groupby('no_of_adults')[target].mean().reset_index()
            fig = px.bar(dewasa, x='no_of_adults', y=target, text_auto='.1f', color_discrete_sequence=[BIRU])
            fig = rapikan(fig)
            fig.update_%%writefile app.py
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import joblib
from streamlit_option_menu import option_menu

# icons from Bootstrap Icons (MIT License)
IKON = {
    'building': '<path d="M15 .5a.5.5 0 0 0-.724-.447l-8 4A.5.5 0 0 0 6 4.5v3.14L.342 9.526A.5.5 0 0 0 0 10v5.5a.5.5 0 0 0 .5.5h9a.5.5 0 0 0 .5-.5V14h1v1.5a.5.5 0 0 0 .5.5h3a.5.5 0 0 0 .5-.5zM2 11h1v1H2zm2 0h1v1H4zm-1 2v1H2v-1zm1 0h1v1H4zm9-10v1h-1V3zM8 5h1v1H8zm1 2v1H8V7zM8 9h1v1H8zm2 0h1v1h-1zm-1 2v1H8v-1zm1 0h1v1h-1zm3-2v1h-1V9zm-1 2h1v1h-1zm-2-4h1v1h-1zm3 0v1h-1V7zm-2-2v1h-1V5zm1 0h1v1h-1z"/>',
    'pintu': '<path d="M1.5 15a.5.5 0 0 0 0 1h13a.5.5 0 0 0 0-1H13V2.5A1.5 1.5 0 0 0 11.5 1H11V.5a.5.5 0 0 0-.57-.495l-7 1A.5.5 0 0 0 3 1.5V15zM11 2h.5a.5.5 0 0 1 .5.5V15h-1zm-2.5 8c-.276 0-.5-.448-.5-1s.224-1 .5-1 .5.448.5 1-.224 1-.5 1"/>',
    'kalender': '<path d="M4 .5a.5.5 0 0 0-1 0V1H2a2 2 0 0 0-2 2v1h16V3a2 2 0 0 0-2-2h-1V.5a.5.5 0 0 0-1 0V1H4zM16 14V5H0v9a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2m-3.5-7h1a.5.5 0 0 1 .5.5v1a.5.5 0 0 1-.5.5h-1a.5.5 0 0 1-.5-.5v-1a.5.5 0 0 1 .5-.5"/>',
    'uang': '<path fill-rule="evenodd" d="M11 15a4 4 0 1 0 0-8 4 4 0 0 0 0 8m5-4a5 5 0 1 1-10 0 5 5 0 0 1 10 0"/>  <path d="M9.438 11.944c.047.596.518 1.06 1.363 1.116v.44h.375v-.443c.875-.061 1.386-.529 1.386-1.207 0-.618-.39-.936-1.09-1.1l-.296-.07v-1.2c.376.043.614.248.671.532h.658c-.047-.575-.54-1.024-1.329-1.073V8.5h-.375v.45c-.747.073-1.255.522-1.255 1.158 0 .562.378.92 1.007 1.066l.248.061v1.272c-.384-.058-.639-.27-.696-.563h-.668zm1.36-1.354c-.369-.085-.569-.26-.569-.522 0-.294.216-.514.572-.578v1.1zm.432.746c.449.104.655.272.655.569 0 .339-.257.571-.709.614v-1.195z"/>  <path d="M1 0a1 1 0 0 0-1 1v8a1 1 0 0 0 1 1h4.083q.088-.517.258-1H3a2 2 0 0 0-2-2V3a2 2 0 0 0 2-2h10a2 2 0 0 0 2 2v3.528c.38.34.717.728 1 1.154V1a1 1 0 0 0-1-1z"/>  <path d="M9.998 5.083 10 5a2 2 0 1 0-3.132 1.65 6 6 0 0 1 3.13-1.567"/>',
    'grafik': '<path fill-rule="evenodd" d="M0 0h1v15h15v1H0zm10 3.5a.5.5 0 0 1 .5-.5h4a.5.5 0 0 1 .5.5v4a.5.5 0 0 1-1 0V4.9l-3.613 4.417a.5.5 0 0 1-.74.037L7.06 6.767l-3.656 5.027a.5.5 0 0 1-.808-.588l4-5.5a.5.5 0 0 1 .758-.06l2.609 2.61L13.445 4H10.5a.5.5 0 0 1-.5-.5"/>',
    'tamu': '<path d="M7 14s-1 0-1-1 1-4 5-4 5 3 5 4-1 1-1 1zm4-6a3 3 0 1 0 0-6 3 3 0 0 0 0 6m-5.784 6A2.24 2.24 0 0 1 5 13c0-1.355.68-2.75 1.936-3.72A6.3 6.3 0 0 0 5 9c-4 0-5 3-5 4s1 1 1 1zM4.5 8a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5"/>',
    'malam': '<path d="M6 .278a.77.77 0 0 1 .08.858 7.2 7.2 0 0 0-.878 3.46c0 4.021 3.278 7.277 7.318 7.277q.792-.001 1.533-.16a.79.79 0 0 1 .81.316.73.73 0 0 1-.031.893A8.35 8.35 0 0 1 8.344 16C3.734 16 0 12.286 0 7.71 0 4.266 2.114 1.312 5.124.06A.75.75 0 0 1 6 .278"/>  <path d="M10.794 3.148a.217.217 0 0 1 .412 0l.387 1.162c.173.518.579.924 1.097 1.097l1.162.387a.217.217 0 0 1 0 .412l-1.162.387a1.73 1.73 0 0 0-1.097 1.097l-.387 1.162a.217.217 0 0 1-.412 0l-.387-1.162A1.73 1.73 0 0 0 9.31 6.593l-1.162-.387a.217.217 0 0 1 0-.412l1.162-.387a1.73 1.73 0 0 0 1.097-1.097zM13.863.099a.145.145 0 0 1 .274 0l.258.774c.115.346.386.617.732.732l.774.258a.145.145 0 0 1 0 .274l-.774.258a1.16 1.16 0 0 0-.732.732l-.258.774a.145.145 0 0 1-.274 0l-.258-.774a1.16 1.16 0 0 0-.732-.732l-.774-.258a.145.145 0 0 1 0-.274l.774-.258c.346-.115.617-.386.732-.732z"/>',
    'piala': '<path d="M2.5.5A.5.5 0 0 1 3 0h10a.5.5 0 0 1 .5.5q0 .807-.034 1.536a3 3 0 1 1-1.133 5.89c-.79 1.865-1.878 2.777-2.833 3.011v2.173l1.425.356c.194.048.377.135.537.255L13.3 15.1a.5.5 0 0 1-.3.9H3a.5.5 0 0 1-.3-.9l1.838-1.379c.16-.12.343-.207.537-.255L6.5 13.11v-2.173c-.955-.234-2.043-1.146-2.833-3.012a3 3 0 1 1-1.132-5.89A33 33 0 0 1 2.5.5m.099 2.54a2 2 0 0 0 .72 3.935c-.333-1.05-.588-2.346-.72-3.935m10.083 3.935a2 2 0 0 0 .72-3.935c-.133 1.59-.388 2.885-.72 3.935"/>',
    'target': '<path d="M8 15A7 7 0 1 1 8 1a7 7 0 0 1 0 14m0 1A8 8 0 1 0 8 0a8 8 0 0 0 0 16"/>  <path d="M8 13A5 5 0 1 1 8 3a5 5 0 0 1 0 10m0 1A6 6 0 1 0 8 2a6 6 0 0 0 0 12"/>  <path d="M8 11a3 3 0 1 1 0-6 3 3 0 0 1 0 6m0 1a4 4 0 1 0 0-8 4 4 0 0 0 0 8"/>  <path d="M9.5 8a1.5 1.5 0 1 1-3 0 1.5 1.5 0 0 1 3 0"/>',
    'tag': '<path d="M2 1a1 1 0 0 0-1 1v4.586a1 1 0 0 0 .293.707l7 7a1 1 0 0 0 1.414 0l4.586-4.586a1 1 0 0 0 0-1.414l-7-7A1 1 0 0 0 6.586 1zm4 3.5a1.5 1.5 0 1 1-3 0 1.5 1.5 0 0 1 3 0"/>',
    'data': '<path d="M6.5 0A1.5 1.5 0 0 0 5 1.5v1A1.5 1.5 0 0 0 6.5 4h3A1.5 1.5 0 0 0 11 2.5v-1A1.5 1.5 0 0 0 9.5 0zm3 1a.5.5 0 0 1 .5.5v1a.5.5 0 0 1-.5.5h-3a.5.5 0 0 1-.5-.5v-1a.5.5 0 0 1 .5-.5z"/>  <path d="M4 1.5H3a2 2 0 0 0-2 2V14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V3.5a2 2 0 0 0-2-2h-1v1A2.5 2.5 0 0 1 9.5 5h-3A2.5 2.5 0 0 1 4 2.5zM10 8a1 1 0 1 1 2 0v5a1 1 0 1 1-2 0zm-6 4a1 1 0 1 1 2 0v1a1 1 0 1 1-2 0zm4-3a1 1 0 0 1 1 1v3a1 1 0 1 1-2 0v-3a1 1 0 0 1 1-1"/>',
}

# ================= KONFIGURASI HALAMAN =================
st.set_page_config(page_title='Hotel Room Price Prediction', layout='wide')

UNGU = '#696CFF'
UNGU_MUDA = '#E7E7FF'
HIJAU = '#71DD37'
BIRU = '#03C3EC'
KUNING = '#FFAB00'
MERAH = '#FF3E1D'
ABU = '#8592A3'
TEKS = '#566A7F'
JUDUL = '#384551'
GARIS = '#D9DEE3'
PALET = [UNGU, BIRU, HIJAU, KUNING, MERAH, ABU, '#A5A7FF']


def ikon(nama, warna=UNGU, ukuran=20):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{ukuran}" height="{ukuran}" '
            f'fill="{warna}" viewBox="0 0 16 16">{IKON[nama]}</svg>')


st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Public+Sans:wght@400;500;600;700&display=swap');

html, body, .stApp, .stMarkdown, p, label, input, button, textarea {{
    font-family: 'Public Sans', Arial, sans-serif !important;
}}
.stApp {{ background-color: #F5F5F9; }}
header[data-testid="stHeader"] {{ background: transparent; }}
.block-container {{ padding-top: 2rem; padding-bottom: 2.5rem; max-width: 1320px; }}
h1, h2, h3, h4 {{ color: {JUDUL} !important; font-weight: 600 !important; }}
p, label {{ color: {TEKS}; }}

/* ---------- sidebar ---------- */
section[data-testid="stSidebar"] {{
    background-color: #FFFFFF;
    box-shadow: 0 2px 6px rgba(67, 89, 113, 0.12);
    border-right: none;
}}

/* ---------- card ---------- */
div[class*="st-key-card"] {{
    background-color: #FFFFFF;
    border: none !important;
    border-radius: 10px;
    box-shadow: 0 2px 6px rgba(67, 89, 113, 0.12);
    padding: 16px 20px;
}}
.judul-card {{ color: {JUDUL}; font-weight: 600; font-size: 16px; margin: 0; }}
.sub-card {{ color: #A1ACB8; font-size: 13px; margin: 2px 0 6px 0; }}

/* ---------- header halaman ---------- */
.kepala {{ margin-bottom: 18px; }}
.kepala .jejak {{ color: #A1ACB8; font-size: 14px; margin: 0; }}
.kepala h2 {{ margin: 2px 0 4px 0; font-size: 26px; }}
.kepala p {{ margin: 0; font-size: 15px; }}

/* ---------- kartu statistik ---------- */
.stat {{
    background: #FFFFFF; border-radius: 10px;
    box-shadow: 0 2px 6px rgba(67, 89, 113, 0.12);
    padding: 20px 22px; height: 100%;
}}
.stat .atas {{ display: flex; justify-content: space-between; align-items: flex-start; }}
.stat .kotak-ikon {{
    width: 42px; height: 42px; border-radius: 8px;
    display: flex; align-items: center; justify-content: center;
}}
.stat .label {{ color: {TEKS}; font-size: 14px; margin: 14px 0 0 0; }}
.stat .nilai {{ color: {JUDUL}; font-size: 24px; font-weight: 600; margin: 2px 0 0 0; }}
.stat .ket {{ font-size: 13px; margin: 4px 0 0 0; }}

/* ---------- banner dan tombol navigasi ---------- */
.judul-banner {{ color: {UNGU} !important; margin: 4px 0 2px 0 !important; font-size: 22px !important; }}
.sub-banner {{ color: #A1ACB8; font-size: 14px; margin: 0 0 6px 0; }}
div[class*="st-key-nav_"] button {{
    background-color: #F5F5F9; border: 1px solid transparent; border-radius: 10px;
    min-height: 72px; padding: 12px 16px; justify-content: flex-start;
    transition: all 0.2s ease;
}}
div[class*="st-key-nav_"] button p {{ color: {JUDUL}; font-size: 15px; font-weight: 600; margin: 0; }}
div[class*="st-key-nav_"] button span[data-testid="stIconMaterial"] {{
    color: {UNGU}; background: #FFFFFF; border-radius: 8px; padding: 8px; font-size: 22px; margin-right: 8px;
}}
div[class*="st-key-nav_"] button:hover {{
    background-color: {UNGU}; border-color: {UNGU}; box-shadow: 0 4px 12px rgba(105, 108, 255, 0.35);
    transform: translateY(-2px);
}}
div[class*="st-key-nav_"] button:hover p {{ color: #FFFFFF; }}

/* ---------- input bergaya sneat ---------- */
div[data-baseweb="select"] > div, div[data-testid="stNumberInputContainer"], div[data-baseweb="input"] {{
    background-color: #FFFFFF !important;
    border: 1px solid {GARIS} !important;
    border-radius: 6px !important;
}}
div[data-baseweb="select"] > div:focus-within, div[data-testid="stNumberInputContainer"]:focus-within {{
    border-color: {UNGU} !important;
    box-shadow: 0 0 0 2px rgba(105, 108, 255, 0.15) !important;
}}
div[data-testid="stNumberInputContainer"] input, div[data-baseweb="input"] input {{ background-color: #FFFFFF !important; }}
div[data-testid="stNumberInput"] button {{ background-color: #FFFFFF !important; border: none !important; color: {TEKS} !important; }}
div[data-testid="stNumberInput"] button:hover {{ background-color: {UNGU_MUDA} !important; color: {UNGU} !important; }}
label[data-testid="stWidgetLabel"] p {{ font-size: 13px; font-weight: 500; color: {TEKS}; }}

/* pilihan berbentuk tombol (pills) */
button[data-variant="pills"] {{
    background-color: #FFFFFF !important; border: 1px solid {GARIS} !important; color: {TEKS} !important;
    border-radius: 6px !important; padding: 6px 14px !important;
}}
button[data-variant="pills"] p {{ color: {TEKS} !important; }}
button[data-variant="pills"]:hover {{ border-color: {UNGU} !important; }}
button[data-variant="pills"]:hover p {{ color: {UNGU} !important; }}
button[data-variant="pills"][aria-checked="true"] {{
    background-color: {UNGU} !important; border-color: {UNGU} !important;
    box-shadow: 0 2px 4px rgba(105, 108, 255, 0.4);
}}
button[data-variant="pills"][aria-checked="true"] p {{ color: #FFFFFF !important; }}

/* slider: warna bawaan merah diubah jadi ungu */
div[data-testid="stSlider"] > div > div {{ filter: hue-rotate(262deg) saturate(1.5) brightness(1.3); }}
div[data-testid="stSliderThumbValue"], div[data-testid="stSliderThumbValue"] * {{ color: #3A3A3A !important; font-weight: 600; }}
div[data-testid="stSliderTickBar"] * {{ color: #6A6A6A !important; }}

/* langkah pada form */
.langkah {{ display: flex; align-items: center; gap: 12px; margin-bottom: 8px; }}
.langkah .no {{
    width: 32px; height: 32px; border-radius: 6px; background: {UNGU_MUDA}; color: {UNGU};
    display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 15px;
}}
.langkah .teks p {{ margin: 0; }}
.langkah .teks .a {{ color: {JUDUL}; font-weight: 600; font-size: 15px; }}
.langkah .teks .b {{ color: #A1ACB8; font-size: 13px; }}

/* panel hasil estimasi */
.panel-hasil {{
    background: linear-gradient(140deg, {UNGU} 0%, #8E90FF 100%);
    border-radius: 10px; box-shadow: 0 4px 14px rgba(105, 108, 255, 0.35);
    padding: 24px 26px; color: #FFFFFF;
}}
.panel-hasil .k {{ color: rgba(255,255,255,0.85); font-size: 14px; margin: 0; }}
.panel-hasil .harga {{ color: #FFFFFF; font-size: 40px; font-weight: 700; margin: 4px 0 0 0; line-height: 1.1; }}
.panel-hasil .per {{ color: rgba(255,255,255,0.85); font-size: 13px; margin: 2px 0 0 0; }}
.panel-hasil .pisah {{ border-top: 1px solid rgba(255,255,255,0.25); margin: 18px 0 14px 0; }}
.panel-hasil .baris {{ display: flex; justify-content: space-between; margin: 6px 0; font-size: 14px; }}
.panel-hasil .baris span {{ color: rgba(255,255,255,0.85); }}
.panel-hasil .baris b {{ color: #FFFFFF; }}

.ringkas {{ background: #FFFFFF; border-radius: 10px; box-shadow: 0 2px 6px rgba(67, 89, 113, 0.12);
           padding: 18px 22px; margin-top: 16px; }}
.ringkas .judul-card {{ margin-bottom: 8px; }}
.ringkas .item {{ display: flex; align-items: flex-start; gap: 12px; padding: 9px 0; border-bottom: 1px dashed #ECEEF1; }}
.ringkas .item:last-child {{ border-bottom: none; }}
.ringkas .item .kotak {{ flex-shrink: 0; width: 34px; height: 34px; border-radius: 6px; display: flex; align-items: center; justify-content: center; }}
.ringkas .item .t1 {{ color: #A1ACB8; font-size: 12px; margin: 0; }}
.ringkas .item .t2 {{ color: {JUDUL}; font-size: 14px; font-weight: 600; margin: 0; }}

.catatan {{ font-family: 'Public Sans', Arial, sans-serif; line-height: 1.6; background: #FFFFFF; border-left: 4px solid {UNGU}; border-radius: 6px;
           box-shadow: 0 2px 6px rgba(67, 89, 113, 0.12); padding: 14px 18px; margin-top: 16px; font-size: 13px; color: {TEKS}; }}
</style>
""", unsafe_allow_html=True)


# ================= LOAD DATA DAN MODEL =================
@st.cache_data
def load_data():
    data = pd.read_csv('data_bersih.csv')
    hasil_eval = pd.read_csv('hasil_eval.csv')
    importance = pd.read_csv('importance.csv')
    return data, hasil_eval, importance

@st.cache_resource
def load_model():
    model = joblib.load('model_rf.pkl')
    kolom_model = joblib.load('kolom_model.pkl')
    return model, kolom_model

data, hasil_eval, importance = load_data()
model, kolom_model = load_model()
target = 'avg_price_per_room'
NAMA_BULAN = ['January', 'February', 'March', 'April', 'May', 'June', 'July',
              'August', 'September', 'October', 'November', 'December']
BULAN_SINGKAT = [b[:3] for b in NAMA_BULAN]
NAMA_SEGMEN = {'Online': 'Online', 'Offline': 'Offline', 'Corporate': 'Corporate',
               'Aviation': 'Aviation', 'Complementary': 'Complementary'}
# Meal Plan 3 tidak dipakai karena tidak ada di data setelah preprocessing
NAMA_MEAL = {'Not Selected': 'No Meal Plan', 'Meal Plan 1': 'Meal Plan 1', 'Meal Plan 2': 'Meal Plan 2'}


# ================= FUNGSI BANTUAN =================
def euro(x):
    return f'€{x:,.2f}'

def angka(x, desimal=3):
    return f'{x:.{desimal}f}'

def kepala(jejak, judul, deskripsi):
    st.markdown(f'<div class="kepala"><p class="jejak">Hotel Room Price Prediction / {jejak}</p>'
                f'<h2>{judul}</h2><p>{deskripsi}</p></div>', unsafe_allow_html=True)

def kartu_stat(nama_ikon, warna, label, nilai, ket='', warna_ket=TEKS):
    st.markdown(f"""
    <div class="stat">
        <div class="atas"><div class="kotak-ikon" style="background-color:{warna}22;">{ikon(nama_ikon, warna)}</div></div>
        <p class="label">{label}</p>
        <p class="nilai">{nilai}</p>
        <p class="ket" style="color:{warna_ket};">{ket}</p>
    </div>
    """, unsafe_allow_html=True)

def judul_card(judul, sub=''):
    st.markdown(f'<p class="judul-card">{judul}</p><p class="sub-card">{sub}</p>', unsafe_allow_html=True)

def langkah(no, judul, sub):
    st.markdown(f'<div class="langkah"><div class="no">{no}</div><div class="teks">'
                f'<p class="a">{judul}</p><p class="b">{sub}</p></div></div>', unsafe_allow_html=True)

def rapikan(fig, tinggi=320):
    fig.update_layout(
        height=tinggi, margin=dict(l=10, r=10, t=10, b=10),
        paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family='Public Sans, Arial, sans-serif', color=TEKS, size=12),
        legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='right', x=1, title=''),
        title=None, hoverlabel=dict(bgcolor='#FFFFFF', font_size=12, font_family='Public Sans, Arial'),
    )
    fig.update_xaxes(showgrid=False, linecolor='#E4E6E8')
    fig.update_yaxes(gridcolor='#ECEEF1', zeroline=False)
    return fig

def tampilkan(fig):
    st.plotly_chart(fig, width='stretch', config={'displayModeBar': False})

ILUSTRASI_HOTEL = f"""
<svg width="270" height="170" viewBox="0 0 270 170" xmlns="http://www.w3.org/2000/svg">
  <rect x="0" y="164" width="270" height="6" rx="3" fill="#ECEEF1"/>
  <rect x="58" y="22" width="150" height="142" rx="4" fill="{UNGU}"/>
  <rect x="58" y="22" width="150" height="14" rx="4" fill="#5F61E6"/>
  <rect x="98" y="6" width="70" height="22" rx="4" fill="{JUDUL}"/>
  <text x="133" y="22" text-anchor="middle" font-family="Arial" font-size="12" font-weight="700" fill="#FFFFFF" letter-spacing="3">HOTEL</text>
  {''.join(f'<rect x="{72 + c*32}" y="{46 + r*24}" width="20" height="14" rx="2" fill="{"#FFFFFF" if (r + c) % 3 else "#FFE7A8"}" opacity="0.92"/>' for r in range(4) for c in range(4))}
  <rect x="110" y="138" width="46" height="26" rx="2" fill="#FFFFFF"/>
  <rect x="132" y="138" width="2" height="26" fill="{UNGU_MUDA}"/>
  <path d="M102 138 L164 138 L158 130 L108 130 Z" fill="{KUNING}"/>
  <rect x="20" y="116" width="38" height="48" rx="3" fill="#A5A7FF"/>
  {''.join(f'<rect x="{26 + c*14}" y="{124 + r*14}" width="9" height="8" rx="1" fill="#FFFFFF" opacity="0.9"/>' for r in range(2) for c in range(2))}
  <rect x="208" y="104" width="40" height="60" rx="3" fill="#A5A7FF"/>
  {''.join(f'<rect x="{215 + c*14}" y="{112 + r*14}" width="9" height="8" rx="1" fill="#FFFFFF" opacity="0.9"/>' for r in range(3) for c in range(2))}
  <circle cx="12" cy="146" r="10" fill="{HIJAU}"/><rect x="11" y="152" width="2" height="12" fill="#5A9E2F"/>
  <circle cx="258" cy="144" r="10" fill="{HIJAU}"/><rect x="257" y="150" width="2" height="14" fill="#5A9E2F"/>
</svg>
"""


# ================= SIDEBAR =================
MENU = ['Overview', 'Price Analysis', 'Model Performance', 'Rate Estimator']

def pilih_menu(nomor):
    st.session_state['pindah'] = nomor

with st.sidebar:
    st.markdown(f"""
    <div style="display:flex; align-items:center; gap:10px; padding:6px 4px 20px 4px;">
        <div style="background:{UNGU}; min-width:38px; height:38px; border-radius:8px;
                    display:flex; align-items:center; justify-content:center;">{ikon('building', '#FFFFFF', 20)}</div>
        <div>
            <p style="font-size:16px; font-weight:700; color:{JUDUL}; margin:0; line-height:1.25;">Hotel Room Price Prediction</p>
            <p style="font-size:12px; color:#A1ACB8; margin:0;">Analytics Dashboard</p>
        </div>
    </div>
    <p style="font-size:11px; color:#A1ACB8; letter-spacing:1px; margin:0 0 6px 8px;">MENU</p>
    """, unsafe_allow_html=True)

    pindah = st.session_state.pop('pindah', None)
    menu = option_menu(
        menu_title=None,
        options=MENU,
        manual_select=pindah,
        key='menu_utama',
        icons=['grid-1x2', 'bar-chart-line', 'cpu', 'calculator'],
        default_index=0,
        styles={
            'container': {'padding': '0', 'background-color': '#FFFFFF'},
            'icon': {'color': TEKS, 'font-size': '17px'},
            'nav-link': {'font-size': '15px', 'color': TEKS, 'margin': '3px 0', 'padding': '10px 14px',
                         'border-radius': '6px', '--hover-color': '#F5F5F9'},
            'nav-link-selected': {'background-color': UNGU_MUDA, 'color': UNGU, 'font-weight': '600'},
        }
    )
    if pindah is not None:
        menu = MENU[pindah]


# ================= HALAMAN OVERVIEW =================
if menu == 'Overview':
    terbaik = hasil_eval.loc[hasil_eval['R2 Test'].idxmax()]
    jumlah = f"{len(data):,}"
    with st.container(border=True, key='card_banner'):
        kiri, kanan = st.columns([5, 2], vertical_alignment='bottom')
        with kiri:
            st.markdown('<h3 class="judul-banner">Hotel Room Price Pattern Analysis</h3>'
                        '<p class="sub-banner">Choose a menu to start exploring</p>', unsafe_allow_html=True)
            n1, n2, n3 = st.columns(3)
            with n1:
                st.button('Price Analysis', key='nav_1', icon=':material/bar_chart:',
                          on_click=pilih_menu, args=(1,), width='stretch')
            with n2:
                st.button('Model Performance', key='nav_2', icon=':material/memory:',
                          on_click=pilih_menu, args=(2,), width='stretch')
            with n3:
                st.button('Rate Estimator', key='nav_3', icon=':material/calculate:',
                          on_click=pilih_menu, args=(3,), width='stretch')
        with kanan:
            st.markdown(f'<div style="text-align:right;">{ILUSTRASI_HOTEL}</div>', unsafe_allow_html=True)
    st.write('')

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        kartu_stat('data', UNGU, 'Total Reservations', jumlah, 'after data preprocessing')
    with c2:
        kartu_stat('uang', HIJAU, 'Average Room Rate', euro(data[target].mean()), 'per room per night')
    with c3:
        kartu_stat('malam', BIRU, 'Average Length of Stay',
                   f"{(data['no_of_weekend_nights'] + data['no_of_week_nights']).mean():.1f} nights",
                   'weekend and weekday nights')
    with c4:
        kartu_stat('piala', KUNING, 'Best Model R²', angka(terbaik['R2 Test']), terbaik['Model'], HIJAU)
    st.write('')

    col1, col2 = st.columns([2, 1])
    with col1:
        with st.container(border=True, key='card_bulan'):
            judul_card('Monthly Rate Trend', 'Average room rate by arrival month')
            bulan = data.groupby('arrival_month')[target].mean().reset_index()
            bulan['Month'] = [BULAN_SINGKAT[b - 1] for b in bulan['arrival_month']]
            fig = go.Figure(go.Scatter(x=bulan['Month'], y=bulan[target], mode='lines+markers',
                                       line=dict(color=UNGU, width=3, shape='spline'),
                                       marker=dict(size=7, color='white', line=dict(color=UNGU, width=2)),
                                       fill='tozeroy', fillcolor='rgba(105,108,255,0.10)',
                                       hovertemplate='%{x}: €%{y:.2f}<extra></extra>'))
            fig = rapikan(fig)
            fig.update_yaxes(range=[bulan[target].min() * 0.85, bulan[target].max() * 1.05], title='Rate (€)')
            tampilkan(fig)
    with col2:
        with st.container(border=True, key='card_segmen'):
            judul_card('Market Segment', 'Share of reservation sources')
            seg = data['market_segment_type'].map(NAMA_SEGMEN).value_counts().reset_index()
            seg.columns = ['Segment', 'Count']
            fig = go.Figure(go.Pie(labels=seg['Segment'], values=seg['Count'], hole=0.68,
                                   marker=dict(colors=PALET, line=dict(color='#FFFFFF', width=2)),
                                   textinfo='none', hovertemplate='%{label}: %{value} (%{percent})<extra></extra>'))
            fig = rapikan(fig)
            fig.update_layout(showlegend=True, legend=dict(orientation='h', x=0.5, xanchor='center', y=-0.12, yanchor='top'),
                              annotations=[dict(text=f"<b>{seg['Count'].iloc[0] / seg['Count'].sum() * 100:.0f}%</b><br>{seg['Segment'].iloc[0]}",
                                                showarrow=False, font=dict(size=16, color=JUDUL))])
            tampilkan(fig)

    col1, col2 = st.columns([1, 2])
    with col1:
        with st.container(border=True, key='card_kamar'):
            judul_card('Most Booked Room Types', 'Number of reservations per room type')
            kamar = data['room_type_reserved'].value_counts().sort_index().reset_index()
            kamar.columns = ['Type', 'Count']
            kamar['Type'] = kamar['Type'].str.replace('Room_Type ', 'Room Type ')
            fig = px.bar(kamar.sort_values('Count'), x='Count', y='Type', orientation='h',
                         color_discrete_sequence=[UNGU], text='Count')
            fig = rapikan(fig, 300)
            fig.update_traces(textposition='outside', cliponaxis=False)
            fig.update_xaxes(title='', showticklabels=False)
            fig.update_yaxes(title='', gridcolor='rgba(0,0,0,0)')
            tampilkan(fig)
    with col2:
        with st.container(border=True, key='card_variabel'):
            judul_card('Research Variables', '1 target variable and 10 predictor variables')
            tabel_var = pd.DataFrame({
                'Variable': ['avg_price_per_room', 'room_type_reserved', 'type_of_meal_plan', 'market_segment_type',
                             'no_of_adults', 'no_of_children', 'no_of_weekend_nights', 'no_of_week_nights',
                             'lead_time', 'arrival_month', 'arrival_year'],
                'Role': ['Target'] + ['Predictor'] * 10,
                'Description': ['Average room price per night (euro)', 'Type of room reserved',
                                'Selected meal plan', 'Market segment of the booking', 'Number of adults',
                                'Number of children', 'Number of weekend nights', 'Number of weekday nights',
                                'Days between booking and arrival', 'Month of arrival', 'Year of arrival']
            })
            st.dataframe(tabel_var, width='stretch', hide_index=True, height=300)


# ================= HALAMAN PRICE ANALYSIS =================
elif menu == 'Price Analysis':
    kepala('Price Analysis', 'Room Price Analysis', 'Room rate patterns based on reservation characteristics.')

    col1, col2 = st.columns(2)
    with col1:
        with st.container(border=True, key='card_distribusi'):
            judul_card('Room Rate Distribution', 'Spread of average room price per night')
            fig = px.histogram(data, x=target, nbins=40, color_discrete_sequence=[UNGU])
            fig = rapikan(fig)
            fig.update_layout(bargap=0.08)
            fig.update_traces(hovertemplate='€%{x}: %{y} reservations<extra></extra>')
            fig.update_xaxes(title='Rate (€)')
            fig.update_yaxes(title='Number of reservations')
            tampilkan(fig)
    with col2:
        with st.container(border=True, key='card_tahun'):
            judul_card('Rate by Year and Month', 'Comparison of 2017 and 2018 rate patterns')
            bulan = data.groupby(['arrival_year', 'arrival_month'])[target].mean().reset_index()
            bulan['Year'] = bulan['arrival_year'].astype(str)
            bulan['Month'] = [BULAN_SINGKAT[b - 1] for b in bulan['arrival_month']]
            fig = px.line(bulan, x='Month', y=target, color='Year', markers=True,
                          color_discrete_sequence=[BIRU, UNGU], category_orders={'Month': BULAN_SINGKAT})
            fig = rapikan(fig)
            fig.update_traces(line=dict(width=3))
            fig.update_yaxes(title='Rate (€)')
            fig.update_xaxes(title='')
            tampilkan(fig)

    with st.container(border=True, key='card_kategori'):
        judul_card('Rate by Category', 'Select a category to compare room rates')
        label_kat = {'Room Type': 'room_type_reserved', 'Meal Plan': 'type_of_meal_plan',
                     'Market Segment': 'market_segment_type'}
        pilih = st.pills('Category', list(label_kat.keys()), default='Room Type',
                         label_visibility='collapsed', key='pilih_kategori')
        pilih = pilih or 'Room Type'
        kolom = label_kat[pilih]

        tampil = data[[kolom, target]].copy()
        if kolom == 'room_type_reserved':
            tampil['Category'] = tampil[kolom].str.replace('Room_Type ', 'Room Type ')
        elif kolom == 'type_of_meal_plan':
            tampil['Category'] = tampil[kolom].map(NAMA_MEAL)
        else:
            tampil['Category'] = tampil[kolom].map(NAMA_SEGMEN)
        urutan = sorted(tampil['Category'].unique())

        c1, c2 = st.columns(2)
        with c1:
            fig = px.box(tampil, x='Category', y=target, category_orders={'Category': urutan},
                         color_discrete_sequence=[UNGU])
            fig = rapikan(fig)
            fig.update_xaxes(title='')
            fig.update_yaxes(title='Rate (€)')
            tampilkan(fig)
        with c2:
            rata = tampil.groupby('Category')[target].mean().reset_index()
            fig = px.bar(rata, x='Category', y=target, text_auto='.1f', category_orders={'Category': urutan},
                         color_discrete_sequence=[UNGU])
            fig = rapikan(fig)
            fig.update_traces(textposition='outside', cliponaxis=False)
            fig.update_xaxes(title='')
            fig.update_yaxes(title='Average rate (€)', range=[0, rata[target].max() * 1.15])
            tampilkan(fig)

    col1, col2 = st.columns(2)
    with col1:
        with st.container(border=True, key='card_dewasa'):
            judul_card('Rate by Number of Adults', 'Average room rate')
            dewasa = data.groupby('no_of_adults')[target].mean().reset_index()
            fig = px.bar(dewasa, x='no_of_adults', y=target, text_auto='.1f', color_discrete_sequence=[BIRU])
            fig = rapikan(fig)
            fig.update_traces(textposition='outside', cliponaxis=False)
            fig.update_xaxes(title='Number of adults', dtick=1)
            fig.update_yaxes(title='Average rate (€)')
            tampilkan(fig)
    with col2:
        with st.container(border=True, key='card_lead'):
            judul_card('Lead Time vs Rate', 'Sample of 3,000 reservations')
            fig = px.scatter(data.sample(3000, random_state=42), x='lead_time', y=target, opacity=0.45,
                             color_discrete_sequence=[UNGU])
            fig = rapikan(fig)
            fig.update_xaxes(title='Lead time (days)')
            fig.update_yaxes(title='Rate (€)')
            tampilkan(fig)


# ================= HALAMAN MODEL PERFORMANCE =================
elif menu == 'Model Performance':
    kepala('Model Performance', 'Model Performance',
           'Comparison of Decision Tree and Random Forest Regression on the test data.')

    dt_row = hasil_eval[hasil_eval['Model'] == 'Decision Tree'].iloc[0]
    rf_row = hasil_eval[hasil_eval['Model'] == 'Random Forest'].iloc[0]

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        kartu_stat('grafik', BIRU, 'Decision Tree R²', angka(dt_row['R2 Test']), f"RMSE {angka(dt_row['RMSE Test'], 2)}")
    with c2:
        kartu_stat('grafik', UNGU, 'Random Forest R²', angka(rf_row['R2 Test']), f"RMSE {angka(rf_row['RMSE Test'], 2)}")
    with c3:
        kartu_stat('target', HIJAU, 'Random Forest MAE', euro(rf_row['MAE Test']), 'average prediction error')
    with c4:
        naik = (rf_row['R2 Test'] - dt_row['R2 Test']) * 100
        kartu_stat('piala', KUNING, 'R² Improvement', f"+{angka(naik, 1)} pts", 'Random Forest performs better', HIJAU)
    st.write('')

    col1, col2 = st.columns(2)
    with col1:
        with st.container(border=True, key='card_r2'):
            judul_card('R² Comparison', 'Training and test data')
            fig = px.bar(hasil_eval, x='Model', y=['R2 Train', 'R2 Test'], barmode='group', text_auto='.3f',
                         color_discrete_sequence=['#C5C6FF', UNGU])
            fig = rapikan(fig)
            fig.update_traces(textposition='outside', cliponaxis=False)
            fig.update_xaxes(title='')
            fig.update_yaxes(title='R²', range=[0, 1.1])
            tampilkan(fig)
    with col2:
        with st.container(border=True, key='card_error'):
            judul_card('Error Comparison', 'RMSE and MAE on test data (€)')
            fig = px.bar(hasil_eval, x='Model', y=['RMSE Test', 'MAE Test'], barmode='group', text_auto='.2f',
                         color_discrete_sequence=[BIRU, HIJAU])
            fig = rapikan(fig)
            fig.update_traces(textposition='outside', cliponaxis=False)
            fig.update_xaxes(title='')
            fig.update_yaxes(title='Error (€)')
            tampilkan(fig)

    col1, col2 = st.columns([3, 2])
    with col1:
        with st.container(border=True, key='card_importance'):
            judul_card('Feature Importance', 'Contribution of each variable to the Random Forest model')
            imp = importance.sort_values('Importance')
            fig = px.bar(imp, x='Importance', y='Variabel', orientation='h', text_auto='.3f',
                         color_discrete_sequence=[UNGU])
            fig = rapikan(fig, tinggi=400)
            fig.update_traces(textposition='outside', cliponaxis=False)
            fig.update_xaxes(title='Importance', range=[0, imp['Importance'].max() * 1.15])
            fig.update_yaxes(title='', gridcolor='rgba(0,0,0,0)')
            tampilkan(fig)
    with col2:
        with st.container(border=True, key='card_tabel'):
            judul_card('Evaluation Table', 'Complete evaluation metrics')
            st.dataframe(hasil_eval.set_index('Model').T.round(4), width='stretch')
            st.markdown(f"""
            <div class="catatan" style="box-shadow:none; background:#F5F5F9; margin-top:10px;">
            <b>Random Forest</b> is the best model, with a higher test R² and lower RMSE and MAE
            than Decision Tree. This model is used in the Rate Estimator.
            </div>
            """, unsafe_allow_html=True)


# ================= HALAMAN RATE ESTIMATOR =================
elif menu == 'Rate Estimator':
    kepala('Rate Estimator', 'Room Rate Estimator',
           'Set the reservation details and the estimated rate updates automatically.')

    kiri, kanan = st.columns([2, 1], gap='medium')

    with kiri:
        with st.container(border=True, key='card_langkah1'):
            langkah(1, 'Room and Package', 'Room type, meal plan, and booking channel')
            tipe = st.pills('Room Type', [f'Type {i}' for i in range(1, 8)], default='Type 1', key='tipe')
            tipe = tipe or 'Type 1'
            meal = st.pills('Meal Plan', list(NAMA_MEAL.values()), default='Meal Plan 1', key='meal')
            meal = meal or 'Meal Plan 1'
            segmen = st.pills('Market Segment', list(NAMA_SEGMEN.values()), default='Online', key='segmen')
            segmen = segmen or 'Online'

        with st.container(border=True, key='card_langkah2'):
            langkah(2, 'Guests and Length of Stay', 'Number of guests and nights')
            c1, c2, c3, c4 = st.columns(4)
            with c1:
                dewasa = st.number_input('Adults', min_value=0, max_value=4, value=2)
            with c2:
                anak = st.number_input('Children', min_value=0, max_value=10, value=0)
            with c3:
                weekend = st.number_input('Weekend Nights', min_value=0, max_value=7, value=1)
            with c4:
                weekday = st.number_input('Weekday Nights', min_value=0, max_value=17, value=2)

        with st.container(border=True, key='card_langkah3'):
            langkah(3, 'Arrival Schedule', 'Arrival month and booking lead time')
            nama_bulan = st.select_slider('Arrival Month', options=NAMA_BULAN, value='August')
            lead_time = st.slider('Lead Time (days before arrival)', min_value=0, max_value=450, value=30)

    # ---------- hitung estimasi ----------
    kode_tipe = tipe.replace('Type ', 'Room_Type ')
    kode_meal = [k for k, v in NAMA_MEAL.items() if v == meal][0]
    kode_segmen = [k for k, v in NAMA_SEGMEN.items() if v == segmen][0]
    bulan = NAMA_BULAN.index(nama_bulan) + 1
    total_malam = weekend + weekday
    tahun = 2018  # tahun dibuat tetap (data terbaru)

    with kanan:
        if total_malam == 0:
            st.warning('The total stay must be at least 1 night.')
        else:
            input_data = pd.DataFrame({
                'room_type_reserved': [kode_tipe],
                'type_of_meal_plan': [kode_meal],
                'market_segment_type': [kode_segmen],
                'no_of_adults': [dewasa],
                'no_of_children': [anak],
                'no_of_weekend_nights': [weekend],
                'no_of_week_nights': [weekday],
                'lead_time': [lead_time],
                'arrival_month': [bulan],
                'arrival_year': [tahun]
            })
            input_data = pd.get_dummies(input_data,
                                        columns=['room_type_reserved', 'type_of_meal_plan', 'market_segment_type'],
                                        dtype=int)
            input_data = input_data.reindex(columns=kolom_model, fill_value=0)

            hasil = model.predict(input_data)[0]
            rata_data = data[target].mean()
            selisih = (hasil - rata_data) / rata_data * 100
            arah = 'above' if selisih >= 0 else 'below'

            st.markdown(f"""
            <div class="panel-hasil">
                <p class="k">Estimated room rate</p>
                <p class="harga">{euro(hasil)}</p>
                <p class="per">per night</p>
                <div class="pisah"></div>
                <div class="baris"><span>Length of stay</span><b>{total_malam} night{'s' if total_malam > 1 else ''}</b></div>
                <div class="baris"><span>Estimated total cost</span><b>{euro(hasil * total_malam)}</b></div>
                <div class="baris"><span>Compared to average</span><b>{angka(abs(selisih), 1)}% {arah}</b></div>
            </div>
            """, unsafe_allow_html=True)

            st.markdown(f"""
            <div class="ringkas">
                <p class="judul-card">Reservation Summary</p>
                <div class="item"><div class="kotak" style="background:{UNGU}22;">{ikon('pintu', UNGU, 16)}</div>
                    <div><p class="t1">Room</p><p class="t2">{tipe} · {meal}</p></div></div>
                <div class="item"><div class="kotak" style="background:{BIRU}22;">{ikon('tamu', BIRU, 16)}</div>
                    <div><p class="t1">Guests</p><p class="t2">{dewasa} adult(s), {anak} child(ren)</p></div></div>
                <div class="item"><div class="kotak" style="background:{HIJAU}22;">{ikon('malam', HIJAU, 16)}</div>
                    <div><p class="t1">Stay</p><p class="t2">{weekend} weekend, {weekday} weekday night(s)</p></div></div>
                <div class="item"><div class="kotak" style="background:{KUNING}22;">{ikon('kalender', KUNING, 16)}</div>
                    <div><p class="t1">Arrival</p><p class="t2">{nama_bulan} · booked {lead_time} days ahead</p></div></div>
                <div class="item"><div class="kotak" style="background:{ABU}22;">{ikon('tag', ABU, 16)}</div>
                    <div><p class="t1">Market Segment</p><p class="t2">{segmen}</p></div></div>
            </div>
            """, unsafe_allow_html=True)traces(textposition='outside', cliponaxis=False)
            fig.update_xaxes(title='Number of adults', dtick=1)
            fig.update_yaxes(title='Average rate (€)')
            tampilkan(fig)
    with col2:
        with st.container(border=True, key='card_lead'):
            judul_card('Lead Time vs Rate', 'Sample of 3,000 reservations')
            fig = px.scatter(data.sample(3000, random_state=42), x='lead_time', y=target, opacity=0.45,
                             color_discrete_sequence=[UNGU])
            fig = rapikan(fig)
            fig.update_xaxes(title='Lead time (days)')
            fig.update_yaxes(title='Rate (€)')
            tampilkan(fig)


# ================= HALAMAN MODEL PERFORMANCE =================
elif menu == 'Model Performance':
    kepala('Model Performance', 'Model Performance',
           'Comparison of Decision Tree and Random Forest Regression on the test data.')

    dt_row = hasil_eval[hasil_eval['Model'] == 'Decision Tree'].iloc[0]
    rf_row = hasil_eval[hasil_eval['Model'] == 'Random Forest'].iloc[0]

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        kartu_stat('grafik', BIRU, 'Decision Tree R²', angka(dt_row['R2 Test']), f"RMSE {angka(dt_row['RMSE Test'], 2)}")
    with c2:
        kartu_stat('grafik', UNGU, 'Random Forest R²', angka(rf_row['R2 Test']), f"RMSE {angka(rf_row['RMSE Test'], 2)}")
    with c3:
        kartu_stat('target', HIJAU, 'Random Forest MAE', euro(rf_row['MAE Test']), 'average prediction error')
    with c4:
        naik = (rf_row['R2 Test'] - dt_row['R2 Test']) * 100
        kartu_stat('piala', KUNING, 'R² Improvement', f"+{angka(naik, 1)} pts", 'Random Forest performs better', HIJAU)
    st.write('')

    col1, col2 = st.columns(2)
    with col1:
        with st.container(border=True, key='card_r2'):
            judul_card('R² Comparison', 'Training and test data')
            fig = px.bar(hasil_eval, x='Model', y=['R2 Train', 'R2 Test'], barmode='group', text_auto='.3f',
                         color_discrete_sequence=['#C5C6FF', UNGU])
            fig = rapikan(fig)
            fig.update_traces(textposition='outside', cliponaxis=False)
            fig.update_xaxes(title='')
            fig.update_yaxes(title='R²', range=[0, 1.1])
            tampilkan(fig)
    with col2:
        with st.container(border=True, key='card_error'):
            judul_card('Error Comparison', 'RMSE and MAE on test data (€)')
            fig = px.bar(hasil_eval, x='Model', y=['RMSE Test', 'MAE Test'], barmode='group', text_auto='.2f',
                         color_discrete_sequence=[BIRU, HIJAU])
            fig = rapikan(fig)
            fig.update_traces(textposition='outside', cliponaxis=False)
            fig.update_xaxes(title='')
            fig.update_yaxes(title='Error (€)')
            tampilkan(fig)

    col1, col2 = st.columns([3, 2])
    with col1:
        with st.container(border=True, key='card_importance'):
            judul_card('Feature Importance', 'Contribution of each variable to the Random Forest model')
            imp = importance.sort_values('Importance')
            fig = px.bar(imp, x='Importance', y='Variabel', orientation='h', text_auto='.3f',
                         color_discrete_sequence=[UNGU])
            fig = rapikan(fig, tinggi=400)
            fig.update_traces(textposition='outside', cliponaxis=False)
            fig.update_xaxes(title='Importance', range=[0, imp['Importance'].max() * 1.15])
            fig.update_yaxes(title='', gridcolor='rgba(0,0,0,0)')
            tampilkan(fig)
    with col2:
        with st.container(border=True, key='card_tabel'):
            judul_card('Evaluation Table', 'Complete evaluation metrics')
            st.dataframe(hasil_eval.set_index('Model').T.round(4), width='stretch')
            st.markdown(f"""
            <div class="catatan" style="box-shadow:none; background:#F5F5F9; margin-top:10px;">
            <b>Random Forest</b> is the best model, with a higher test R² and lower RMSE and MAE
            than Decision Tree. This model is used in the Rate Estimator.
            </div>
            """, unsafe_allow_html=True)


# ================= HALAMAN RATE ESTIMATOR =================
elif menu == 'Rate Estimator':
    kepala('Rate Estimator', 'Room Rate Estimator',
           'Set the reservation details and the estimated rate updates automatically.')

    kiri, kanan = st.columns([2, 1], gap='medium')

    with kiri:
        with st.container(border=True, key='card_langkah1'):
            langkah(1, 'Room and Package', 'Room type, meal plan, and booking channel')
            tipe = st.pills('Room Type', [f'Type {i}' for i in range(1, 8)], default='Type 1', key='tipe')
            tipe = tipe or 'Type 1'
            meal = st.pills('Meal Plan', list(NAMA_MEAL.values()), default='Meal Plan 1', key='meal')
            meal = meal or 'Meal Plan 1'
            segmen = st.pills('Market Segment', list(NAMA_SEGMEN.values()), default='Online', key='segmen')
            segmen = segmen or 'Online'

        with st.container(border=True, key='card_langkah2'):
            langkah(2, 'Guests and Length of Stay', 'Number of guests and nights')
            c1, c2, c3, c4 = st.columns(4)
            with c1:
                dewasa = st.number_input('Adults', min_value=0, max_value=4, value=2)
            with c2:
                anak = st.number_input('Children', min_value=0, max_value=10, value=0)
            with c3:
                weekend = st.number_input('Weekend Nights', min_value=0, max_value=7, value=1)
            with c4:
                weekday = st.number_input('Weekday Nights', min_value=0, max_value=17, value=2)

        with st.container(border=True, key='card_langkah3'):
            langkah(3, 'Arrival Schedule', 'Arrival month and booking lead time')
            nama_bulan = st.select_slider('Arrival Month', options=NAMA_BULAN, value='August')
            lead_time = st.slider('Lead Time (days before arrival)', min_value=0, max_value=450, value=30)

    # ---------- hitung estimasi ----------
    kode_tipe = tipe.replace('Type ', 'Room_Type ')
    kode_meal = [k for k, v in NAMA_MEAL.items() if v == meal][0]
    kode_segmen = [k for k, v in NAMA_SEGMEN.items() if v == segmen][0]
    bulan = NAMA_BULAN.index(nama_bulan) + 1
    total_malam = weekend + weekday
    tahun = 2018  # tahun dibuat tetap (data terbaru)

    with kanan:
        if total_malam == 0:
            st.warning('The total stay must be at least 1 night.')
        else:
            input_data = pd.DataFrame({
                'room_type_reserved': [kode_tipe],
                'type_of_meal_plan': [kode_meal],
                'market_segment_type': [kode_segmen],
                'no_of_adults': [dewasa],
                'no_of_children': [anak],
                'no_of_weekend_nights': [weekend],
                'no_of_week_nights': [weekday],
                'lead_time': [lead_time],
                'arrival_month': [bulan],
                'arrival_year': [tahun]
            })
            input_data = pd.get_dummies(input_data,
                                        columns=['room_type_reserved', 'type_of_meal_plan', 'market_segment_type'],
                                        dtype=int)
            input_data = input_data.reindex(columns=kolom_model, fill_value=0)

            hasil = model.predict(input_data)[0]
            rata_data = data[target].mean()
            selisih = (hasil - rata_data) / rata_data * 100
            arah = 'above' if selisih >= 0 else 'below'

            st.markdown(f"""
            <div class="panel-hasil">
                <p class="k">Estimated room rate</p>
                <p class="harga">{euro(hasil)}</p>
                <p class="per">per night</p>
                <div class="pisah"></div>
                <div class="baris"><span>Length of stay</span><b>{total_malam} night{'s' if total_malam > 1 else ''}</b></div>
                <div class="baris"><span>Estimated total cost</span><b>{euro(hasil * total_malam)}</b></div>
                <div class="baris"><span>Compared to average</span><b>{angka(abs(selisih), 1)}% {arah}</b></div>
            </div>
            """, unsafe_allow_html=True)

            st.markdown(f"""
            <div class="ringkas">
                <p class="judul-card">Reservation Summary</p>
                <div class="item"><div class="kotak" style="background:{UNGU}22;">{ikon('pintu', UNGU, 16)}</div>
                    <div><p class="t1">Room</p><p class="t2">{tipe} · {meal}</p></div></div>
                <div class="item"><div class="kotak" style="background:{BIRU}22;">{ikon('tamu', BIRU, 16)}</div>
                    <div><p class="t1">Guests</p><p class="t2">{dewasa} adult(s), {anak} child(ren)</p></div></div>
                <div class="item"><div class="kotak" style="background:{HIJAU}22;">{ikon('malam', HIJAU, 16)}</div>
                    <div><p class="t1">Stay</p><p class="t2">{weekend} weekend, {weekday} weekday night(s)</p></div></div>
                <div class="item"><div class="kotak" style="background:{KUNING}22;">{ikon('kalender', KUNING, 16)}</div>
                    <div><p class="t1">Arrival</p><p class="t2">{nama_bulan} · booked {lead_time} days ahead</p></div></div>
                <div class="item"><div class="kotak" style="background:{ABU}22;">{ikon('tag', ABU, 16)}</div>
                    <div><p class="t1">Market Segment</p><p class="t2">{segmen}</p></div></div>
            </div>
            """, unsafe_allow_html=True)
