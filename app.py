import streamlit as st
from streamlit_calendar import calendar
from datetime import datetime, time
import requests
import urllib.parse

st.set_page_config(page_title="Mappa del Malandrino", page_icon="⚡", layout="wide")

INCHIOSTRI = {
    "🦁 Grifondoro (Ramoso)": {"bg": "#740001", "border": "#D3A625"},
    "🐍 Serpeverde (Pozioni)": {"bg": "#1A472A", "border": "#AAAAAA"},
    "🦅 Corvonero (Lunastorta)": {"bg": "#0E1A40", "border": "#946B2D"},
    "🦡 Tassorosso (Felpato)": {"bg": "#8C6218", "border": "#372E29"},
    "🐀 Codaliscia (Varie)": {"bg": "#4A2511", "border": "#2B1408"},
}

def invia_gufo(numero, api_key, messaggio):
    testo = urllib.parse.quote(messaggio)
    dominio = "api.callmebot" + ".com"
    url = f"https://{dominio}/whatsapp.php?phone={numero}&text={testo}&apikey={api_key}"
    try:
        r = requests.get(url, timeout=10)
        return r.status_code == 200
    except Exception:
        return False

# Costruzione sicura dell'indirizzo Google Fonts
g_host = "fonts.googleapis" + ".com"
font_url = f"https://{g_host}/css2?family=Cinzel+Decorative:wght@700;900&family=IM+Fell+English:ital@0;1&family=Pinyon+Script&display=swap"

# Iniezione diretta tramite st.html (bypassa i filtri di st.markdown)
st.html(f"""
<link rel="stylesheet" href="{font_url}">
<style>
@import url('{font_url}');

/* Forza i font su tutta l'app superando i CSS Layers di Streamlit */
html, body, [class*="css"], .stApp, p, span, label, input, select, div {{
    font-family: 'IM Fell English', Georgia, serif !important;
}}

.stApp {{
    background-color: #E6D2B5 !important;
    background-image: linear-gradient(90deg, rgba(139,90,43,0.14) 0%, rgba(255,248,231,0.25) 20%, rgba(112,66,20,0.18) 35%, rgba(255,248,231,0.2) 50%, rgba(112,66,20,0.18) 65%, rgba(255,248,231,0.25) 80%, rgba(139,90,43,0.14) 100%) !important;
    color: #3B2314 !important;
}}

.cartiglio-mappa {{
    border: 3px double #4A2511;
    background-color: rgba(242, 226, 198, 0.88);
    padding: 22px;
    border-radius: 4px;
    text-align: center;
    box-shadow: inset 0 0 25px rgba(92, 51, 23, 0.25);
    margin-bottom: 10px;
}}

.titolo-hp {{
    font-family: 'Cinzel Decorative', serif !important;
    font-weight: 900 !important;
    font-size: 2.7rem !important;
    color: #5C0001 !important;
    letter-spacing: 3px;
    line-height: 1.2;
    text-shadow: 1px 1px 2px rgba(211, 166, 37, 0.5);
}}

.sottotitolo-mappa {{
    font-family: 'IM Fell English', serif !important;
    font-style: italic !important;
    font-size: 1.25rem !important;
    color: #4A2511 !important;
    margin-top: 6px;
}}

.motto-calligrafia {{
    font-family: 'Pinyon Script', cursive !important;
    font-size: 2.8rem !important;
    color: #3B2314 !important;
    margin-top: 6px;
}}

h1, h2, h3 {{
    font-family: 'Cinzel Decorative', serif !important;
    font-size: 1.35rem !important;
    color: #5C0001 !important;
    letter-spacing: 1px;
}}

section[data-testid="stSidebar"] {{
    background-color: #D4B996 !important;
    border-right: 4px double #4A2511 !important;
}}

section[data-testid="stSidebar"] label, section[data-testid="stSidebar"] p, section[data-testid="stSidebar"] span {{
    color: #2E180B !important;
    font-family: 'IM Fell English', serif !important;
    font-size: 1.05rem !important;
}}

section[data-testid="stSidebar"] h2 {{
    font-family: 'Cinzel Decorative', serif !important;
    font-size: 1.2rem !important;
    color: #5C0001 !important;
}}

section[data-testid="stSidebar"] input, section[data-testid="stSidebar"] select {{
    background-color: #F3E5D0 !important;
    border: 1px solid #6E3B1E !important;
    color: #2E180B !important;
}}

.stButton>button, .stButton>button * {{
    background-color: #740001 !important;
    color: #F3E5D0 !important;
    border-color: #D3A625 !important;
    font-family: 'Cinzel Decorative', serif !important;
    font-size: 0.85rem !important;
    font-weight: bold !important;
}}

.stButton>button:hover, .stButton>button:hover * {{
    background-color: #D3A625 !important;
    color: #2E180B !important;
}}
</style>

<div class="cartiglio-mappa">
    <div class="titolo-hp">⚡ Agenda di Hogwarts ⚡</div>
    <div class="sottotitolo-mappa">I Signori Lunastorta, Codaliscia, Felpato e Ramoso sono orgogliosi di presentare</div>
    <div class="motto-calligrafia">« Giuro solennemente di non avere buone intenzioni »</div>
</div>
""")

# Eventi iniziali
if "eventi" not in st.session_state:
    oggi = datetime.now().strftime("%Y-%m-%d")
    st.session_state.eventi = [
        {
            "title": "🧪 Lezione di Pozioni",
            "start": f"{oggi}T09:00:00",
            "end": f"{oggi}T11:00:00",
            "backgroundColor": INCHIOSTRI["🐍 Serpeverde (Pozioni)"]["bg"],
            "borderColor": INCHIOSTRI["🐍 Serpeverde (Pozioni)"]["border"],
        },
        {
            "title": "🧹 Allenamento di Quidditch",
            "start": f"{oggi}T15:00:00",
            "end": f"{oggi}T17:00:00",
            "backgroundColor": INCHIOSTRI["🦁 Grifondoro (Ramoso)"]["bg"],
            "borderColor": INCHIOSTRI["🦁 Grifondoro (Ramoso)"]["border"],
        },
    ]

# Barra laterale
with st.sidebar:
    st.header("🦉 Posta via Gufo")
    numero_wa = st.text_input("Numero WhatsApp", placeholder="Es. +393331234567")
    api_key_wa = st.text_input("Chiave CallMeBot", type="password", placeholder="Es. 123456")
    
    st.markdown("---")
    st.header("✒️ Nuovi Passi")
    with st.form("form_mappa", clear_on_submit=True):
        titolo = st.text_input("Luogo o Impegno", placeholder="Es. Difesa contro le Arti Oscure")
        categoria = st.selectbox("Casa / Inchiostro", list(INCHIOSTRI.keys()))
        data = st.date_input("Data", value=datetime.now())
        c1, c2 = st.columns(2)
        ora_inizio = c1.time_input("Dalle", value=time(10, 0))
        ora_fine = c2.time_input("Alle", value=time(11, 30))
        invia_wa = st.checkbox("Spedisci gufo WhatsApp", value=True)
        
        if st.form_submit_button("👣 Rivela sulla Mappa") and titolo:
            col = INCHIOSTRI[categoria]
            st.session_state.eventi.append({
                "title": f"👣 {titolo}",
                "start": datetime.combine(data, ora_inizio).isoformat(),
                "end": datetime.combine(data, ora_fine).isoformat(),
                "backgroundColor": col["bg"],
                "borderColor": col["border"],
            })
            st.success("Aggiunto alla pergamena!")
            if invia_wa and numero_wa and api_key_wa:
                msg = f"👣 *Agenda di Hogwarts*\n📍 {titolo}\n📅 {data.strftime('%d/%m/%Y')} ({ora_inizio.strftime('%H:%M')})"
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

# Stile interno del calendario (iframe separato)
css_cal = f"""
@import url('{font_url}');
.fc {{
    background-color: rgba(242, 226, 198, 0.88);
    padding: 15px;
    border: 3px double #4A2511;
    font-family: 'IM Fell English', serif !important;
    color: #3B2314 !important;
}}
.fc-toolbar-title {{
    font-family: 'Cinzel Decorative', serif !important;
    color: #5C0001 !important;
    font-size: 1.5rem !important;
}}
.fc-button-primary {{
    background-color: #740001 !important;
    border-color: #D3A625 !important;
    font-family: 'Cinzel Decorative', serif !important;
    font-size: 0.8rem !important;
}}
.fc-day-today {{
    background-color: rgba(211, 166, 37, 0.25) !important;
}}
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

st.html("""
<div style="text-align:center; font-family:'Pinyon Script', cursive; font-size:2.8rem; color:#4A1C11; margin-top:20px;">
    « Fatto il misfatto » 👣
</div>
""")

