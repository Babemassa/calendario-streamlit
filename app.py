import streamlit as st
from streamlit_calendar import calendar
from datetime import datetime, time

# Configurazione pagina
st.set_page_config(page_title="Agenda di Hogwarts", page_icon="⚡", layout="wide")

# Colori delle 4 Case di Hogwarts
CASE_HOGWARTS = {
    "🦁 Grifondoro": {"bg": "#740001", "border": "#D3A625"},
    "🐍 Serpeverde": {"bg": "#1A472A", "border": "#AAAAAA"},
    "🦅 Corvonero": {"bg": "#0E1A40", "border": "#946B2D"},
    "🦡 Tassorosso": {"bg": "#ECB939", "border": "#372E29"},
    "📜 Generale / Ministero": {"bg": "#4A3525", "border": "#D4AF37"},
}

# CSS Personalizzato: Font Google (Cinzel) + Sfondo Pergamena + Stile Oro/Bordeaux
st.markdown("""
    <style>
    @import url('https://googleapis.com');

    /* Sfondo principale stile pergamena antica */
    .stApp {
        background-color: #F4EBD9;
        background-image: radial-gradient(#E6D5B8 1px, transparent 1px);
        background-size: 20px 20px;
        color: #2C1E16;
        font-family: 'Lora', serif;
    }

    /* Titoli in stile Hogwarts */
    h1, h2, h3 {
        font-family: 'Cinzel', serif !important;
        color: #5C0001 !important;
        text-shadow: 1px 1px 2px rgba(211, 166, 37, 0.4);
    }

    /* Barra laterale scura stile sala comune */
    [data-testid="stSidebar"] {
        background-color: #241914;
        color: #F4EBD9;
        border-right: 3px solid #D3A625;
    }
    [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] label {
        color: #D3A625 !important;
    }

    /* Pulsanti dorati */
    .stButton>button {
        background-color: #740001;
        color: #F4EBD9;
        border: 2px solid #D3A625;
        font-family: 'Cinzel', serif;
        font-weight: bold;
        border-radius: 8px;
        transition: 0.3s;
    }
    .stButton>button:hover {
        background-color: #D3A625;
        color: #241914;
        border-color: #740001;
    }
    </style>
""", unsafe_allow_html=True)

# Intestazione
st.title("⚡ Agenda Magica di Hogwarts")
st.markdown("*"Giuro solennemente di non avere buone intenzioni..."*")

# Eventi iniziali a tema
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

# Barra laterale per creare nuovi impegni magici
with st.sidebar:
    st.header("🦉 Nuovo Gufo / Impegno")
    with st.form("form_magico", clear_on_submit=True):
        titolo = st.text_input("Incantesimo o Evento", placeholder="Es. Difesa contro le Arti Oscure...")
        casa = st.selectbox("Casa / Categoria", list(CASE_HOGWARTS.keys()))
        data = st.date_input("Data", value=datetime.now())
        
        col1, col2 = st.columns(2)
        with col1:
            ora_inizio = st.time_input("Inizio", value=time(10, 0))
        with col2:
            ora_fine = st.time_input("Fine", value=time(11, 30))
            
        invia = st.form_submit_button("✨ Evoca nel Calendario")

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
            st.success("Fatto! Evento aggiunto alla pergamena.")

# Personalizzazione grafica interna del calendario
custom_css = """
    .fc {
        background-color: rgba(255, 250, 240, 0.85);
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

# Dettaglio evento al click
if stato_calendario.get("eventClick"):
    ev = stato_calendario["eventClick"]["event"]
    st.info(f"🪄 **Dettagli evento selezionato:** {ev['title']} — Inizio: {ev['start']}")

st.markdown("---")
st.caption("✨ *Fatto il misfatto.*")
