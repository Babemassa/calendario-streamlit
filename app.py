import streamlit as st
from streamlit_calendar import calendar
from datetime import datetime, time
import requests
import urllib.parse

st.set_page_config(page_title="Agenda di Hogwarts", page_icon="⚡", layout="wide")

CASE_HOGWARTS = {
    "🦁 Grifondoro": {"bg": "#740001", "border": "#D3A625"},
    "🐍 Serpeverde": {"bg": "#1A472A", "border": "#AAAAAA"},
    "🦅 Corvonero": {"bg": "#0E1A40", "border": "#946B2D"},
    "🦡 Tassorosso": {"bg": "#ECB939", "border": "#372E29"},
    "📜 Generale / Ministero": {"bg": "#4A3525", "border": "#D4AF37"},
}

def invia_gufo_whatsapp(numero, api_key, messaggio):
    testo_codificato = urllib.parse.quote(messaggio)
    url = f"https://callmebot.com{numero}&text={testo_codificato}&apikey={api_key}"
    try:
        risposta = requests.get(url, timeout=10)
        return risposta.status_code == 200
    except Exception:
        return False

st.markdown("""
    <style>
    @import url('https://googleapis.com');

    .stApp {
        background-color: #F4EBD9 !important;
        background-image: radial-gradient(#E6D5B8 1px, transparent 1px) !important;
        background-size: 20px 20px !important;
        color: #2C1E16 !important;
        font-family: 'Lora', serif !important;
    }
    h1, h2, h3 {
        font-family: 'Cinzel', serif !important;
        color: #5C0001 !important;
        text-shadow: 1px 1px 2px rgba(211, 166, 37, 0.4);
    }
    section[data-testid="stSidebar"] {
        background-color: #241914 !important;
        border-right: 3px solid #D3A625;
    }
    section[data-testid="stSidebar"] * {
        color: #F4EBD9 !important;
    }
    section[data-testid="stSidebar"] h1, section[data-testid="stSidebar"] h2 {
        color: #D3A625 !important;
    }
    section[data-testid="stSidebar"] input, section[data-testid="stSidebar"] select {
        color: #2C1E16 !important;
        background-color: #F4EBD9 !important;
    }
    .stButton>button {
        background-color: #740001 !important;
        color: #F4EBD9 !important;
        border: 2px solid #D3A625 !important;
        font-family: 'Cinzel', serif !important;
        font-weight: bold !important;
        border-radius: 8px !important;
    }
    .stButton>button:hover {
        background-color: #D3A625 !important;
        color: #241914 !important;
    }
    </style>
""", unsafe_allow_html=True)

st.title("⚡ Agenda Magica di Hogwarts")
st.markdown("*Giuro solennemente di non avere buone intenzioni...*")

if "eventi" not in st.session_state:
    oggi = datetime.now().strftime("%Y-%m-%d")
    st.session_state.eventi = [
        {
            "title": "🧪 Lezione di Pozioni (Piton)",
            "start": f"{oggi}T09:00:00",
            "end": f"{oggi}T11:00:00",
            "backgroundColor": CASE_HOGWARTS["🐍 Serpeverde"]["bg"],
            "borderColor": CASE_HOGWARTS["🐍 Serpeverde"]["border"],
        },
        {
            "title": "🧹 Allenamento di Quidditch",
            "start": f"{oggi}T15:00:00",
            "end": f"{oggi}T17:00:00",
            "backgroundColor": CASE_HOGWARTS["🦁 Grifondoro"]["bg"],
            "borderColor": CASE_HOGWARTS["🦁 Grifondoro"]["border"],
        }
    ]

with st.sidebar:
    st.header("🦉 Impostazioni Gufo WhatsApp")
    numero_wa = st.text_input("Tuo numero (con prefisso)", placeholder="Es. +393331234567")
    api_key_wa = st.text_input("API Key CallMeBot", type="password", placeholder="Es. 123456")
    
    st.markdown("---")
    st.header("✨ Nuovo Impegno")
    with st.form("form_magico", clear_on_submit=True):
        titolo = st.text_input("Incantesimo o Evento", placeholder="Es. Esame di Trasfigurazione")
        casa = st.selectbox("Casa / Categoria", list(CASE_HOGWARTS.keys()))
        data = st.date_input("Data", value=datetime.now())
        
        col1, col2 = st.columns(2)
        with col1:
            ora_inizio = st.time_input("Inizio", value=time(10, 0))
        with col2:
            ora_fine = st.time_input("Fine", value=time(11, 30))
            
        invia_subito_wa = st.checkbox("Invia subito promemoria su WhatsApp", value=True)
        invia = st.form_submit_button("🪄 Evoca nel Calendario")

        if invia and titolo:
            inizio_iso = datetime.combine(data, ora_inizio).isoformat()
            fine_iso = datetime.combine(data, ora_fine).isoformat()
            colori_scelti = CASE_HOGWARTS[casa]
            
            st.session_state.eventi.append({
                "title": titolo,
                "start": inizio_iso,
                "end": fine_iso,
                "backgroundColor": colori_scelti["bg"],
                "borderColor": colori_scelti["border"],
            })
            st.success("Evento aggiunto alla pergamena!")

            if invia_subito_wa:
                if numero_wa and api_key_wa:
                    testo_msg = (
                        f"🦉 *Posta via Gufo da Hogwarts!*\n\n"
                        f"📌 *Impegno:* {titolo}\n"
                        f"🏰 *Casa:* {casa}\n"
                        f"📅 *Data:* {data.strftime('%d/%m/%Y')}\n"
                        f"⏰ *Orario:* {ora_inizio.strftime('%H:%M')} - {ora_fine.strftime('%H:%M')}"
                    )
                    if invia_gufo_whatsapp(numero_wa, api_key_wa, testo_msg):
                        st.toast("🦉 Gufo WhatsApp spedito con successo!")
                    else:
                        st.error("Il gufo si è perso! Controlla numero e API Key.")
                else:
                    st.warning("Inserisci numero e API Key in alto per ricevere il messaggio WhatsApp.")

    st.markdown("---")
    if st.button("📜 Invia Riepilogo Oggi su WhatsApp"):
        if numero_wa and api_key_wa:
            oggi_str = datetime.now().strftime("%Y-%m-%d")
            eventi_oggi = [e for e in st.session_state.eventi if e["start"].startswith(oggi_str)]
            
            if eventi_oggi:
                lista_testo = "\n".join([f"- {e['title']} (ore {e['start'][11:16]})" for e in eventi_oggi])
                msg_riepilogo = f"⚡ *Agenda di Hogwarts per oggi:*\n\n{lista_testo}\n\n_Fatto il misfatto!_"
                if invia_gufo_whatsapp(numero_wa, api_key_wa, msg_riepilogo):
                    st.success("Riepilogo inviato su WhatsApp!")
                else:
                    st.error("Errore durante l'invio.")
            else:
                st.info("Nessun impegno previsto per oggi.")
        else:
            st.warning("Inserisci numero e API Key in alto.")

custom_css = """
    .fc {
        background-color: rgba(255, 250, 240, 0.9);
        padding: 15px;
        border-radius: 12px;
        border: 2px solid #D3A625;
        box-shadow: 0 4px 15px rgba(0,0,0,0.15);
    }
    .fc-toolbar-title {
        font-family: 'Cinzel', serif !important;
        color: #740001 !important;
    }
    .fc-button-primary {
        background-color: #5C0001 !important;
        border-color: #D3A625 !important;
    }
    .fc-day-today {
        background-color: rgba(211, 166, 37, 0.25) !important;
    }
"""

opzioni_calendario = {
    "editable": True,
    "selectable": True,
    "locale": "it",
    "initialView": "dayGridMonth",
    "headerToolbar": {
        "left": "today prev,next",
        "center": "title",
        "right": "dayGridMonth,timeGridWeek,timeGridDay,listWeek",
    },
    "buttonText": {
        "today": "Oggi",
        "month": "Mese",
        "week": "Settimana",
        "day": "Giorno",
        "list": "Pergamena",
    },
}

stato_calendario = calendar(
    events=st.session_state.eventi,
    options=opzioni_calendario,
    custom_css=custom_css,
    key="calendario_hogwarts"
)

if stato_calendario.get("eventClick"):
    ev = stato_calendario["eventClick"]["event"]
    st.info(f"🪄 **Dettagli evento:** {ev['title']} — Inizio: {ev['start']}")
    if st.button("🦉 Rimanda questo promemoria su WhatsApp"):
        if numero_wa and api_key_wa:
            msg = f"🦉 *Promemoria Magico:* {ev['title']}\n📅 Data e ora: {ev['start'].replace('T', ' ')}"
            if invia_gufo_whatsapp(numero_wa, api_key_wa, msg):
                st.success("Promemoria inviato su WhatsApp!")
        else:
            st.warning("Inserisci numero e API Key nella barra laterale.")

st.markdown("---")
st.caption("✨ *Fatto il misfatto.*")