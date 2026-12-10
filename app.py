import streamlit as st
from streamlit_calendar import calendar
from datetime import datetime, time
import requests
import urllib.parse

st.set_page_config(page_title="Mappa del Malandrino - Agenda", page_icon="👣", layout="wide")

# Inchiostri della Mappa del Malandrino al posto dei colori accesi
INCHIOSTRI_MAPPA = {
    "👣 Lunastorta (Studio / Libri)": {"bg": "#4A2511", "border": "#2B1408"},
    "🦌 Ramoso (Sport / Quidditch)": {"bg": "#6E1E16", "border": "#3B0D08"},
    "🐕 Felpato (Uscite / Svago)": {"bg": "#2B2B2B", "border": "#121212"},
    "🐀 Codaliscia (Commissioni / Varie)": {"bg": "#5E4934", "border": "#33261A"},
    "📜 Ministero / Importante": {"bg": "#7A3E1D", "border": "#3D1C0A"},
}

def invia_gufo_whatsapp(numero, api_key, messaggio):
    testo_codificato = urllib.parse.quote(messaggio)
    url = f"https://callmebot.com{numero}&text={testo_codificato}&apikey={api_key}"
    try:
        risposta = requests.get(url, timeout=10)
        return risposta.status_code == 200
    except Exception:
        return False

# CSS Tema Mappa del Malandrino: Pergamena invecchiata, pieghe verticali e font calligrafici
st.markdown("""
    <style>
    @import url('https://googleapis.com');

    /* Sfondo principale: Pergamena con effetto pieghe verticali della Mappa */
    .stApp {
        background-color: #E6D2B5 !important;
        background-image: 
            linear-gradient(90deg, 
                rgba(139, 90, 43, 0.14) 0%, 
                rgba(255, 248, 231, 0.25) 18%, 
                rgba(112, 66, 20, 0.18) 33%, 
                rgba(255, 248, 231, 0.2) 50%, 
                rgba(112, 66, 20, 0.18) 67%, 
                rgba(255, 248, 231, 0.25) 84%, 
                rgba(139, 90, 43, 0.14) 100%
            ),
            radial-gradient(circle, rgba(230,210,181,0.4) 0%, rgba(173,138,94,0.45) 100%) !important;
        color: #3B2314 !important;
        font-family: 'IM Fell English', serif !important;
    }

    /* Cartiglio superiore stile Mappa del Malandrino */
    .cartiglio-mappa {
        border: 3px double #4A2511;
        background-color: rgba(242, 226, 198, 0.75);
        padding: 18px 25px;
        border-radius: 4px;
        text-align: center;
        box-shadow: inset 0 0 25px rgba(92, 51, 23, 0.25), 0 4px 10px rgba(59, 35, 20, 0.2);
        margin-bottom: 20px;
    }

    .titolo-principale {
        font-family: 'IM Fell English SC', serif !important;
        font-size: 2.7rem !important;
        color: #4A1C11 !important;
        letter-spacing: 3px;
        margin: 0;
        text-transform: uppercase;
    }

    .motto-calligrafico {
        font-family: 'Tangerine', cursive !important;
        font-size: 2.3rem !important;
        color: #5C2C16 !important;
        margin-top: 2px;
        margin-bottom: 0;
    }

    h1, h2, h3 {
        font-family: 'IM Fell English SC', serif !important;
        color: #4A1C11 !important;
    }

    /* Barra laterale stile pergamena brunita con bordi doppi */
    section[data-testid="stSidebar"] {
        background-color: #D4B996 !important;
        background-image: linear-gradient(180deg, rgba(92, 51, 23, 0.12) 0%, rgba(92, 51, 23, 0.22) 100%) !important;
        border-right: 4px double #4A2511 !important;
    }
    section[data-testid="stSidebar"] * {
        color: #2E180B !important;
        font-family: 'IM Fell English', serif !important;
    }
    section[data-testid="stSidebar"] h1, section[data-testid="stSidebar"] h2 {
        font-family: 'IM Fell English SC', serif !important;
        color: #4A1C11 !important;
        border-bottom: 1px solid #6E3B1E;
        padding-bottom: 4px;
    }
    section[data-testid="stSidebar"] input, section[data-testid="stSidebar"] select {
        background-color: #F3E5D0 !important;
        border: 1px solid #6E3B1E !important;
        color: #2E180B !important;
    }

    /* Pulsanti stile timbro a ceralacca / inchiostro */
    .stButton>button {
        background-color: #5C1A12 !important;
        color: #F3E5D0 !important;
        border: 2px double #D4AF37 !important;
        font-family: 'IM Fell English SC', serif !important;
        letter-spacing: 1px;
        border-radius: 3px !important;
        box-shadow: 2px 2px 5px rgba(46, 24, 11, 0.35);
    }
    .stButton>button:hover {
        background-color: #3B110B !important;
        color: #FFF5E4 !important;
        border-color: #F3E5D0 !important;
    }
    </style>
""", unsafe_allow_html=True)

# Intestazione con cartiglio decorato
st.markdown("""
    <div class="cartiglio-mappa">
        <div class="titolo-principale">👣 I Signori Lunastorta, Codaliscia, Felpato e Ramoso 👣</div>
        <div class="motto-calligrafico">« Giuro solennemente di non avere buone intenzioni »</div>
    </div>
""", unsafe_allow_html=True)

if "eventi" not in st.session_state:
    oggi = datetime.now().strftime("%Y-%m-%d")
    st.session_state.eventi = [
        {
            "title": "👣 Pozioni nei Sotterranei",
            "start": f"{oggi}T09:00:00",
            "end": f"{oggi}T11:00:00",
            "backgroundColor": INCHIOSTRI_MAPPA["👣 Lunastorta (Studio / Libri)"]["bg"],
            "borderColor": INCHIOSTRI_MAPPA["👣 Lunastorta (Studio / Libri)"]["border"],
        },
        {
            "title": "🦌 Campo da Quidditch",
            "start": f"{oggi}T15:00:00",
            "end": f"{oggi}T17:00:00",
            "backgroundColor": INCHIOSTRI_MAPPA["🦌 Ramoso (Sport / Quidditch)"]["bg"],
            "borderColor": INCHIOSTRI_MAPPA["🦌 Ramoso (Sport / Quidditch)"]["border"],
        }
    ]

with st.sidebar:
    st.header("🦉 Posta via Gufo (WhatsApp)")
    numero_wa = st.text_input("Numero con prefisso", placeholder="Es. +393331234567")
    api_key_wa = st.text_input("Chiave Segreta CallMeBot", type="password", placeholder="Es. 123456")
    
    st.markdown("---")
    st.header("✒️ Traccia Nuovi Passi")
    with st.form("form_mappa", clear_on_submit=True):
        titolo = st.text_input("Luogo o Impegno", placeholder="Es. Passaggio segreto per Hogsmeade")
        malandrino = st.selectbox("Inchiostro / Autore", list(INCHIOSTRI_MAPPA.keys()))
        data = st.date_input("Data", value=datetime.now())
        
        col1, col2 = st.columns(2)
        with col1:
            ora_inizio = st.time_input("Dalle", value=time(10, 0))
        with col2:
            ora_fine = st.time_input("Alle", value=time(11, 30))
            
        invia_subito_wa = st.checkbox("Spedisci subito un gufo WhatsApp", value=True)
        invia = st.form_submit_button("👣 Rivela sulla Mappa")

        if invia and titolo:
            inizio_iso = datetime.combine(data, ora_inizio).isoformat()
            fine_iso = datetime.combine(data, ora_fine).isoformat()
            colori_scelti = INCHIOSTRI_MAPPA[malandrino]
            
            st.session_state.eventi.append({
                "title": f"👣 {titolo}",
                "start": inizio_iso,
                "end": fine_iso,
                "backgroundColor": colori_scelti["bg"],
                "borderColor": colori_scelti["border"],
            })
            st.success("Impronte aggiunte alla pergamena!")

            if invia_subito_wa:
                if numero_wa and api_key_wa:
                    testo_msg = (
                        f"👣 *Mappa del Malandrino - Avvistamento!*\n\n"
                        f"📍 *Impegno:* {titolo}\n"
                        f"✒️ *Categoria:* {malandrino}\n"
                        f"📅 *Data:* {data.strftime('%d/%m/%Y')}\n"
                        f"⏳ *Ora:* {ora_inizio.strftime('%H:%M')} - {ora_fine.strftime('%H:%M')}"
                    )
                    if invia_gufo_whatsapp(numero_wa, api_key_wa, testo_msg):
                        st.toast("🦉 Gufo spedito con successo!")
                    else:
                        st.error("Il gufo ha smarrito la rotta. Controlla numero e API Key.")
                else:
                    st.warning("Inserisci numero e chiave segreta in alto.")

    st.markdown("---")
    if st.button("📜 Invia Mappa del Giorno su WhatsApp"):
        if numero_wa and api_key_wa:
            oggi_str = datetime.now().strftime("%Y-%m-%d")
            eventi_oggi = [e for e in st.session_state.eventi if e["start"].startswith(oggi_str)]
            
            if eventi_oggi:
                lista_testo = "\n".join([f"• {e['title']} ({e['start'][11:16]})" for e in eventi_oggi])
                msg_riepilogo = f"👣 *Passi rivelati sulla Mappa oggi:*\n\n{lista_testo}\n\n_Fatto il misfatto._"
                if invia_gufo_whatsapp(numero_wa, api_key_wa, msg_riepilogo):
                    st.success("Mappa inviata su WhatsApp!")
                else:
                    st.error("Errore durante l'invio.")
            else:
                st.info("Nessun passo rilevato sulla mappa oggi.")
        else:
            st.warning("Inserisci numero e chiave segreta in alto.")

# Stile interno del calendario come una vera tavola della Mappa del Malandrino
custom_css = """
    .fc {
        background-color: rgba(242, 226, 198, 0.82);
        padding: 18px;
        border-radius: 4px;
        border: 3px double #4A2511;
        box-shadow: inset 0 0 30px rgba(92, 51, 23, 0.22), 0 6px 15px rgba(46, 24, 11, 0.25);
        font-family: 'IM Fell English', serif !important;
        color: #3B2314 !important;
    }
    .fc-toolbar-title {
        font-family: 'IM Fell English SC', serif !important;
        color: #4A1C11 !important;
        font-size: 1.8rem !important;
        letter-spacing: 2px;
    }
    .fc-col-header-cell {
        background-color: rgba(139, 90, 43, 0.2) !important;
        font-family: 'IM Fell English SC', serif !important;
        border-color: #6E3B1E !important;
    }
    .fc-daygrid-day, .fc-timegrid-slot, .fc-scrollgrid {
        border-color: rgba(110, 59, 30, 0.45) !important;
    }