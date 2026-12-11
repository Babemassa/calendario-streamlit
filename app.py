import streamlit as st
from streamlit_calendar import calendar
from datetime import datetime
import plotly.graph_objects as go
import numpy as np

# 1. Configurazione della pagina (Deve essere la prima istruzione)
st.set_page_config(page_title="Il Diario del Mago - Hogwarts Hub", page_icon="🪄", layout="wide")

# 2. Inizializzazione dello Stato Magico della Mappa e del Tempo
if "eventi_magici" not in st.session_state:
    st.session_state.eventi_magici = [
        {"id": 1, "title": "⚡ Compleanno di Harry Potter", "start": "2027-07-31", "end": "2027-07-31", "color": "#740001"},
        {"id": 2, "title": "🚂 Espresso per Hogwarts - Binario 9¾", "start": "2027-09-01T11:00:00", "end": "2027-09-01T17:00:00", "color": "#220f06"},
        {"id": 3, "title": "🎃 Banchetto di Halloween in Sala Grande", "start": "2027-10-31T18:00:00", "end": "2027-10-31T23:00:00", "color": "#e67e22"},
    ]

if "membri_weasley" not in st.session_state:
    st.session_state.membri_weasley = {
        "Molly": "Casa 🏡", "Arthur": "Lavoro 💼", "Bill": "In Viaggio 🌍",
        "Charlie": "Pericolo Mortale 🐉", "Percy": "Ministero 🏛️", 
        "George": "Negozio 🎭", "Ron": "Hogwarts 🏰", "Ginny": "Quidditch 🧹", "Harry": "Hogwarts 🏰"
    }

if "pagina_attiva" not in st.session_state:
    st.session_state.pagina_attiva = "🏠 Sala Comune"

# 3. INIEZIONE CSS GLOBALE - GOOGLE FONTS DI HARRY POTTER FORZATI
st.markdown("""
    <style>
    @import url('https://googleapis.com');
    
    /* Sfondo Notte Magica a Hogwarts e Font Pergamena Antica Universale */
    .stApp, html, body, [data-testid="stAppViewContainer"], [class*="st-emotion-cache"], p, span, label, li {
        font-family: 'Goudy Bookletter 1911', Georgia, serif !important;
        color: #e2d1b7 !important;
    }
    .stApp { background: radial-gradient(circle, #1a1510 0%, #0d0a08 100%) !important; }
    
    /* Titoli Monumentali ad Incisione Dorata */
    h1, h2, h3, [class*="st-emotion-cache"] h1, [class*="st-emotion-cache"] h2, [class*="st-emotion-cache"] h3 {
        font-family: 'Cinzel Decorative', Georgia, serif !important;
        color: #ffcc00 !important;
        text-shadow: 3px 3px 6px #000000, 0 0 15px rgba(255, 204, 0, 0.4);
        font-weight: 700 !important;
        letter-spacing: 2px;
        text-align: center;
    }
    
    /* Sidebar Studio di Albus Silente */
    [data-testid="stSidebar"], [data-testid="stSidebar"] *, [data-testid="stSidebar"] span {
        background-color: #0f0c09 !important;
        border-right: 1px double #8c6d3d !important;
        font-family: 'Goudy Bookletter 1911', serif !important;
    }
    
    /* Scatole di testo, Menu a tendina e Selettori */
    input, select, textarea, div[data-baseweb="select"] *, option {
        font-family: 'Goudy Bookletter 1911', serif !important;
        background-color: #261f18 !important;
        color: #ffcc00 !important;
    }
    
    /* Pulsanti trasmutati in Sigilli Runici con effetto Glow */
    .stButton>button, .stButton>button * {
        font-family: 'MedievalSharp', cursive !important;
        background: linear-gradient(135deg, #8c6d3d 0%, #594223 100%) !important;
        color: #ffffff !important;
        border: 2px solid #ffcc00 !important;
        border-radius: 8px !important;
        box-shadow: 0px 4px 10px rgba(0, 0, 0, 0.7);
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background: linear-gradient(135deg, #ffcc00 0%, #8c6d3d 100%) !important;
        box-shadow: 0px 0px 15px #ffcc00;
        transform: scale(1.02);
    }
    .stButton>button:hover * { color: #000000 !important; }
    
    /* Disattiva menu Streamlit standard non magici */
    #MainMenu, footer, header {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)

# --- SIDEBAR: Navigazione delle Pergamene ---
st.sidebar.markdown("<h2 style='font-size: 1.5rem; text-align: center;'>📜 Indice Magico</h2>", unsafe_allow_html=True)
def cambia_pag():
    st.session_state.pagina_attiva = st.session_state.scelta_sidebar

pagine = ["🏠 Sala Comune", "📅 Mappa del Malandrino", "⚙️ Decreto Didattico"]
schermata = st.sidebar.radio("Sfoglia le pergamene:", pagine, key="scelta_sidebar", index=pagine.index(st.session_state.pagina_attiva), on_change=cambia_pag)
schermata = st.session_state.pagina_attiva

# ---------------------------------------------------------
# 1. PAGINA PRINCIPALE: SALA COMUNE & OROLOGIO WEASLEY
# ---------------------------------------------------------
if schermata == "🏠 Sala Comune":
    st.markdown("<h1>🕰️ L'Orologio della Famiglia Weasley</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-style: italic; color: #b89c72;'>Un antico manufatto astronomico che traccia la posizione delle anime della casata.</p>", unsafe_allow_html=True)
    
    # Passaporta Rapida per il Calendario delle Scadenze
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🔮 Usa la Passaporta per il Calendario delle Scadenze →", use_container_width=True):
        st.session_state.pagina_attiva = "📅 Mappa del Malandrino"
        st.rerun()
        
    posizioni = ["Casa 🏡", "Hogwarts 🏰", "Lavoro 💼", "Ministero 🏛️", "Negozio 🎭", "Quidditch 🧹", "In Viaggio 🌍", "Pericolo Mortale 🐉", "Prigione ⛓️"]
    fig = go.Figure()
    angoli = np.linspace(0, 360, len(posizioni), endpoint=False)
    
    fig.add_trace(go.Scatterpolar(r=[1]*len(posizioni), theta=angoli, mode="text", text=posizioni, textfont=dict(size=14, color="#ffcc00", family="Cinzel Decorative")))
    
    colori = ["#740001", "#1a472a", "#0e1a40", "#ffec6e", "#e67e22", "#9b59b6", "#1abc9c", "#d35400", "#7f8c8d"]
    for i, (membro, loc) in enumerate(st.session_state.membri_weasley.items()):
        if loc in posizioni:
            ang = angoli[posizioni.index(loc)]
            fig.add_trace(go.Scatterpolar(r=[0, 0.75], theta=[ang, ang], mode="lines+markers+text", name=membro, line=dict(width=3, color=colori[i % len(colori)]), text=["", f"✨ {membro}"], textposition="top center", textfont=dict(family="Goudy Bookletter 1911", color="#e2d1b7")))
            
    fig.update_layout(polar=dict(angularaxis=dict(showgrid=True, gridcolor="#3d2d1d", showticklabels=False), radialaxis=dict(showgrid=False, showticklabels=False), bgcolor="#15100c"), showlegend=True, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", height=500)
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("### 🪄 Incantesimo di Localizzazione")
    col1, col2 = st.columns(2)
    with col1: chi = st.selectbox("Mago o Strega:", list(st.session_state.membri_weasley.keys()))
    with col2: dove = st.selectbox("Destinazione:", posizioni)
    if st.button("Muovi Lancetta ⚡"):
        st.session_state.membri_weasley[chi] = dove
        st.rerun()

# ---------------------------------------------------------
# 2. PAGINA CALENDARIO: MAPPA DEL MALANDRINO
# ---------------------------------------------------------
elif schermata == "📅 Mappa del Malandrino":
    st.markdown("<h1>🐾 Mappa del Malandrino delle Scadenze</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-style: italic; color: #b89c72;'>\"Giuro solennemente di non avere buone intenzioni.\" Trascina o clicca i tuoi impegni magici.</p>", unsafe_allow_html=True)
    
    opzioni_cal = {"editable": True, "selectable": True, "firstDay": 1, "locale": "it", "headerToolbar": {"left": "prev,next today", "center": "title", "right": "dayGridMonth,timeGridWeek"}, "initialView": "dayGridMonth"}
    
    st.markdown("""
        <style>
        .fc { background: #1c1510 !important; color: #ffcc00 !important; font-family: 'Goudy Bookletter 1911', serif !important; border: 1px solid #8c6d3d; }
        .fc-col-header-cell { background: #2d2218 !important; color: #ffcc00 !important; font-family: 'Cinzel Decorative', serif !important; }
        .fc-daygrid-day { border: 1px solid #3d2d1d !important; }
        .fc-day-today { background: rgba(255, 204, 0, 0.15) !important; }
        .fc-button { background: #594223 !important; border: 1px solid #ffcc00 !important; color: white !important; font-family: 'MedievalSharp', cursive !important; }
        .fc-button-active { background: #ffcc00 !important; color: black !important; }
        .fc-event { border-radius: 4px !important; font-weight: bold !important; font-family: 'Goudy Bookletter 1911', serif !important; }
        </style>
    """, unsafe_allow_html=True)
    
    risultato_cal = calendar(events=st.session_state.eventi_magici, options=opzioni_cal, key="cal_hogwarts_final")
    
    if risultato_cal.get("eventChange"):
        ev_m = risultato_cal["eventChange"]["event"]
        for ev in st.session_state.eventi_magici:
            if str(ev["id"]) == str(ev_m["id"]):
                ev["start"], ev["end"] = ev_m["start"], ev_m.get("end", ev_m["start"])
        st.success("Flusso temporale alterato! ✨")
        st.rerun()
        
    if risultato_cal.get("eventClick"):
        st.info(f"🔮 **Pergamena di Rivelazione:** {risultato_cal['eventClick']['event']['title']}")

# ---------------------------------------------------------
# 3. PAGINA GESTIONE: DECRETI DIDATTICI
# ---------------------------------------------------------
elif schermata == "⚙️ Decreto Didattico":
    st.markdown("<h1>📜 Ufficio dei Decreti Didattici</h1>", unsafe_allow_html=True)
    st.markdown("### 📝 Firma un nuovo decreto (Aggiungi Evento)")
    
    col1, col2 = st.columns(2)
    with col1:
        titolo = st.text_input("Titolo Sancitura Magica:")
        data = st.date_input("Giorno stabilito:", datetime.now())
    with col2:
        ora = st.time_input("Rintocco orario:", datetime.now().time())
        casa = st.selectbox("Sigillo Casa:", ["Grifondoro 🦁", "Serpeverde 🐍", "Corvonero 🦅", "Tassorosso 🦡"])
        

