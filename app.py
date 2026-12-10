import streamlit as st
from streamlit_calendar import calendar
from datetime import datetime, time
import requests
import urllib.parse

st.set_page_config(page_title="Mappa del Malandrino", page_icon="👣", layout="wide")

INCHIOSTRI = {
    "👣 Lunastorta (Studio / Libri)": {"bg": "#4A2511", "border": "#2B1408"},
    "🦌 Ramoso (Sport / Quidditch)": {"bg": "#6E1E16", "border": "#3B0D08"},
    "🐕 Felpato (Uscite / Svago)": {"bg": "#2B2B2B", "border": "#121212"},
    "🐀 Codaliscia (Commissioni / Varie)": {"bg": "#5E4934", "border": "#33261A"},
    "📜 Ministero / Importante": {"bg": "#7A3E1D", "border": "#3D1C0A"},
}

def invia_gufo(numero, api_key, messaggio):
    testo = urllib.parse.quote(messaggio)
    url = f"https://callmebot.com{numero}&text={testo}&apikey={api_key}"
    try:
        r = requests.get(url, timeout=10)
        return r.status_code == 200
    except Exception:
        return False

# Caricamento diretto dei font Google tramite tag <link> completo
st.markdown("""
<link rel="preconnect" href="https://googleapis.com">
<link rel="preconnect" href="https://gstatic.com" crossorigin>
<link href="https://googleapis.com" rel="stylesheet">

<style>
.stApp {
    background-color: #E6D2B5 !important;
    background-image: linear-gradient(90deg, rgba(139,90,43,0.14) 0%, rgba(255,248,231,0.25) 20%, rgba(112,66,20,0.18) 35%, rgba(255,248,231,0.2) 50%, rgba(112,66,20,0.18) 65%, rgba(255,248,231,0.25) 80%, rgba(139,90,43,0.14) 100%) !important;
    color: #3B2314 !important;
    font-family: 'IM Fell English', Georgia, serif !important;
}
.cartiglio-mappa {
    border: 3px double #4A2511;
    background-color: rgba(242, 226, 198, 0.85);
    padding: 20px;
    border-radius: 4px;
    text-align: center;
    box-shadow: inset 0 0 25px rgba(92, 51, 23, 0.25);
    margin-bottom: 20px;
}
.titolo-mappa {
    font-family: 'Cinzel Decorative', Georgia, serif !important;
    font-weight: 900 !important;
    font-size: 2.6rem !important;
    color: #4A1C11 !important;
    letter-spacing: 3px;
    line-height: 1.2;
}
.sottotitolo-mappa {
    font-family: 'IM Fell English', Georgia, serif !important;
    font-style: italic !important;
    font-size: 1.25rem !important;
    color: #5C2C16 !important;
    margin-top: 4px;
}
.motto-calligrafia {
    font-family: 'Pinyon Script', cursive !important;
    font-size: 2.5rem !important;
    color: #4A1C11 !important;
    margin-top: 6px;
}
h1, h2, h3 {
    font-family: 'Cinzel Decorative', Georgia, serif !important;
    font-size: 1.4rem !important;
    color: #4A1C11 !important;
    letter-spacing: 1px;
}
section[data-testid="stSidebar"] {
    background-color: #D4B996 !important;
    border-right: 4px double #4A2511 !important;
}
section[data-testid="stSidebar"] label, section[data-testid="stSidebar"] p, section[data-testid="stSidebar"] span {
    color: #2E180B !important;
    font-family: 'IM Fell English', Georgia, serif !important;
    font-size: 1.05rem !important;
}
section[data-testid="stSidebar"] h2 {
    font-family: 'Cinzel Decorative', Georgia, serif !important;
    font-size: 1.25rem !important;
    color: #4A1C11 !important;
}
section[data-testid="stSidebar"] input, section[data-testid="stSidebar"] select {
    background-color: #F3E5D0 !important;
    border: 1px solid #6E3B1E !important;
    color: #2E180B !important;
}
.stButton>button {
    background-color: #5C1A12 !important;
    color: #F3E5D0 !important;
    border: 2px double #D4AF37 !important;
    font-family: 'Cinzel Decorative', Georgia, serif !important;
    font-size: 0.85rem !important;
    font-weight: bold !important;
}
</style>
<div class="cartiglio-mappa">
    <div class="titolo-mappa">Mappa del Malandrino</div>
    <div class="sottotitolo-mappa">I Signori Lunastorta, Codaliscia, Felpato e Ramoso sono orgogliosi di presentare</div>
    <div class="motto-calligrafia">« Giuro solennemente di non avere buone intenzioni »</div>
</div>
""", unsafe_allow_html=True)

if "eventi" not in st.session_state:
    oggi = datetime.now().strftime("%Y-%m-%d")
    st.session_state.eventi = [
        {"title": "👣 Pozioni nei Sotterranei", "start": f"{oggi}T09:00:00", "end": f"{oggi}T11:00:00", "backgroundColor": "#4A2511", "borderColor": "#2B1408"},
        {"title": "🦌 Campo da Quidditch", "start": f"{oggi}T15:00:00", "end": f"{oggi}T17:00:00", "backgroundColor": "#6E1E16", "borderColor": "#3B0D08"},
    ]

with st.sidebar:
    st.header("🦉 Posta via Gufo")
    numero_wa = st.text_input("Numero WhatsApp", placeholder="Es. +393331234567")
    api_key_wa = st.text_input("Chiave CallMeBot", type="password", placeholder="Es. 123456")
    st.markdown("---")
    st.header("✒️ Nuovi Passi")
    with st.form("form_mappa", clear_on_submit=True):
        titolo = st.text_input("Luogo o Impegno", placeholder="Es. Hogsmeade")
        malandrino = st.selectbox("Inchiostro", list(INCHIOSTRI.keys()))
        data = st.date_input("Data", value=datetime.now())
        c1, c2 = st.columns(2)
        ora_inizio = c1.time_input("Dalle", value=time(10, 0))
        ora_fine = c2.time_input("Alle", value=time(11, 30))
        invia_wa = st.checkbox("Spedisci gufo WhatsApp", value=True)
        if st.form_submit_button("👣 Rivela sulla Mappa") and titolo:
            col = INCHIOSTRI[malandrino]
            st.session_state.eventi.append({
                "title": f"👣 {titolo}",
                "start": datetime.combine(data, ora_inizio).isoformat(),
                "end": datetime.combine(data, ora_fine).isoformat(),
                "backgroundColor": col["bg"],
                "borderColor": col["border"],
            })
            st.success("Aggiunto alla pergamena!")
            if invia_wa and numero_wa and api_key_wa:
                msg = f"👣 *Mappa del Malandrino*\n📍 {titolo}\n📅 {data.strftime('%d/%m/%Y')} ({ora_inizio.strftime('%H:%M')})"
                if invia_gufo(numero_wa, api_key_wa, msg):
                    st.toast("🦉 Gufo spedito!")
                else:
                    st.error("Errore invio gufo.")

    st.markdown("---")
    if st.button("📜 Invia Mappa di Oggi"):
        if numero_wa and api_key_wa:
            oggi_str = datetime.now().strftime("%Y-%m-%d")
            ev_oggi = [e for e in st.session_state.eventi if e["start"].startswith(oggi_str)]
            if ev_oggi:
                testo_lista = "\n".join([f"• {e['title']} ({e['start'][11:16]})" for e in ev_oggi])
                if invia_gufo(numero_wa, api_key_wa, f"👣 *Passi di oggi:*\n{testo_lista}"):
                    st.success("Mappa inviata!")
            else:
                st.info("Nessun passo oggi.")
        else:
            st.warning("Inserisci numero e chiave in alto.")

css_cal = """
@import url('https://googleapis.com');
.fc { background-color: rgba(242, 226, 198, 0.85); padding: 15px; border: 3px double #4A2511; font-family: 'IM Fell English', serif; color: #3B2314; }
.fc-toolbar-title { font-family: 'Cinzel Decorative', serif !important; color: #4A1C11 !important; font-size: 1.5rem !important; }
.fc-button-primary { background-color: #4A2511 !important; border-color: #D4AF37 !important; font-family: 'Cinzel Decorative', serif !important; font-size: 0.8rem !important; }
"""

opzioni = {
    "editable": True,
    "selectable": True,
    "locale": "it",
    "initialView": "dayGridMonth",
    "headerToolbar": {"left": "today prev,next", "center": "title", "right": "dayGridMonth,timeGridWeek,listWeek"},
    "buttonText": {"today": "Oggi", "month": "Mese", "week": "Settimana", "list": "Pergamena"},
}

stato = calendar(events=st.session_state.eventi, options=opzioni, custom_css=css_cal, key="mappa_malandrino")

if stato.get("eventClick"):
    ev = stato["eventClick"]["event"]
    st.info(f"👣 **Avvistamento:** {ev['title']} — {ev['start'].replace('T', ' ')}")
    if st.button("🦉 Rimanda su WhatsApp") and numero_wa and api_key_wa:
        if invia_gufo(numero_wa, api_key_wa, f"👣 *Promemoria:* {ev['title']} ({ev['start'].replace('T', ' ')})"):
            st.success("Inviato!")

st.markdown("""
<div style="text-align:center; font-family:'Pinyon Script', cursive; font-size:2.6rem; color:#4A1C11; margin-top:20px;">
    « Fatto il misfatto » 👣
</div>
""", unsafe_allow_html=True)
