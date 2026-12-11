import streamlit as st
from streamlit_calendar import calendar
from datetime import datetime
import plotly.graph_objects as go
import numpy as np

# 1. Configurazione della pagina (Deve essere la prima istruzione)
st.set_page_config(
    page_title="Il Diario del Mago - Hogwarts Hub",
    page_icon="🪄",
    layout="wide"
)

# 2. Inizializzazione dello Stato Magico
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
        "George": "Negozio 🎭", "Ron": "Hogwarts 🏰", "Ginny": "Quidditch 🧹",
        "Harry": "Hogwarts 🏰"
    }

if "pagina_attiva" not in st.session_state:
    st.session_state.pagina_attiva = "🏠 Sala Comune"

# 3. INIEZIONE CSS GLOBALE - FORZATURA TOTALE FONT HARRY POTTER
st.markdown("""
    <style>
    /* Caricamento corretto dei Font da Google Fonts */
    @import url('https://googleapis.com');
    
    /* 1. Sfondo Notte Magica globale */
    .stApp {
        background: radial-gradient(circle, #1a1510 0%, #0d0a08 100%) !important;
    }
    
    /* 2. Forzatura Universale del carattere Serif su TUTTA la pagina e i componenti interni di Streamlit */
    html, body, [data-testid="stAppViewContainer"], [class*="st-emotion-cache"] {
        font-family: 'Goudy Bookletter 1911', Georgia, serif !important;
        color: #e2d1b7 !important;
    }
    
    /* 3. Titoli in stile Intarsio Dorato della saga */
    h1, h2, h3, [class*="st-emotion-cache"] h1, [class*="st-emotion-cache"] h2, [class*="st-emotion-cache"] h3 {
        font-family: 'Cinzel Decorative', Georgia, serif !important;
        color: #ffcc00 !important;
        text-shadow: 3px 3px 6px #000000, 0 0 15px rgba(255, 204, 0, 0.4);
        font-weight: 700 !important;
        letter-spacing: 2px;
        text-align: center;
    }
    
    /* 4. Menu e Sidebar nello stile dello studio di Albus Silente */
    [data-testid="stSidebar"], [data-testid="stSidebar"] *, [data-testid="stSidebar"] span {
        background-color: #0f0c09 !important;
        border-right: 1px double #8c6d3d !important;
        font-family: 'Goudy Bookletter 1911', serif !important;
    }
    
    /* 5. Input di testo, Menu a tendina e Selettori stile pietra/pergamena scura */
    input, select, textarea, div[data-baseweb="select"] *, option {
        font-family: 'Goudy Bookletter 1911', serif !important;
        background-color: #261f18 !important;
        color: #ffcc00 !important;
    }
    
    /* 6. Pulsanti di interazione trasmutati in Sigilli Runici */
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
    .stButton>button:hover * {
        color: #000000 !important;
    }
    
    /* Disattiva intestazioni e loghi moderni non magici */
    #MainMenu, footer, header {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)

# --- SIDEBAR: Navigazione fra i Capitoli ---
st.sidebar.markdown("<h2 style='font-size: 1.5rem; text-align: center;'>📜 Indice Magico</h2>", unsafe_allow_html=True)

def aggiorna_da_sidebar():
    st.session_state.pagina_attiva = st.session_state.scelta_sidebar

pagine_disponibili = ["🏠 Sala Comune", "📅 Mappa del Malandrino", "⚙️ Decreto Didattico"]

schermata = st.sidebar.radio(
    "Sfoglia le pergamene:", 
    pagine_disponibili,
    key="scelta_sidebar",
    index=pagine_disponibili.index(st.session_state.pagina_attiva),
    on_change=aggiorna_da_sidebar
)

schermata = st.session_state.pagina_attiva

# ---------------------------------------------------------
# 1. PAGINA PRINCIPALE: SALA COMUNE & OROLOGIO WEASLEY
# ---------------------------------------------------------
if schermata == "🏠 Sala Comune":
    st.markdown("<h1>🕰️ L'Orologio della Famiglia Weasley</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-style: italic; color: #b89c72;'>Un antico manufatto che rivela la posizione esatta di ogni anima della casata.</p>", unsafe_allow_html=True)
    
    # Passaporta Rapida per il Calendario
    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns([1, 2, 1])
    with c2:
        if st.button("🔮 Usa la Passaporta per il Calendario delle Scadenze →", use_container_width=True):
            st.session_state.pagina_attiva = "📅 Mappa del Malandrino"
            st.rerun()
    st.markdown("<br>", unsafe_allow_html=True)

    # Costruzione Quadrante Orologio Weasley
    posizioni = ["Casa 🏡", "Hogwarts 🏰", "Lavoro 💼", "Ministero 🏛️", "Negozio 🎭", "Quidditch 🧹", "In Viaggio 🌍", "Pericolo Mortale 🐉", "Prigione ⛓️"]
    num_posizioni = len(posizioni)
    
    fig = go.Figure()
    angoli = np.linspace(0, 360, num_posizioni, endpoint=False)
    
    fig.add_trace(go.Scatterpolar(
        r=[1]*num_posizioni, theta=angoli, mode="text", text=posizioni,
        textfont=dict(size=14, color="#ffcc00", family="Cinzel Decorative")
    ))
    
    colori_magici = ["#740001", "#1a472a", "#0e1a40", "#ffec6e", "#e67e22", "#9b59b6", "#1abc9c", "#d35400", "#7f8c8d"]
    for i, (membro, loc) in enumerate(st.session_state.membri_weasley.items()):
        if loc in posizioni:
            idx = posizioni.index(loc)
            ang = angoli[idx]
            fig.add_trace(go.Scatterpolar(
                r=[0, 0.75], theta=[ang, ang], mode="lines+markers+text",
                name=membro, 
                line=dict(width=3, color=colori_magici[i % len(colori_magici)]),
                text=["", f"✨ {membro}"], textposition="top center",
                textfont=dict(family="Goudy Bookletter 1911", color="#e2d1b7")
            ))
            
    fig.update_layout(
        polar=dict(
            angularaxis=dict(showgrid=True, gridcolor="#3d2d1d", showticklabels=False, ticks=""),
            radialaxis=dict(showgrid=False, showticklabels=False, ticks=""),
            bgcolor="#15100c"
        ),
        showlegend=True, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", height=500
    )
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("<h3>🪄 Incantesimo di Localizzazione Homonculous</h3>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        chi = st.selectbox("Scegli la strega o il mago:", list(st.session_state.membri_weasley.keys()))
    with col2:
        dove = st.selectbox("Punta la bacchetta su una nuova destinazione:", posizioni)
        
    if st.button("Traccia Posizione ⚡"):
        st.session_state.membri_weasley[chi] = dove
        st.success(f"La lancetta di {chi} si è mossa magicamente verso {dove}!")
        st.rerun()

# ---------------------------------------------------------
# 2. PAGINA CALENDARIO: MAPPA DEL MALANDRINO
# ---------------------------------------------------------
elif schermata == "📅 Mappa del Malandrino":
    st.markdown("<h1>🐾 Mappa del Malandrino delle Scadenze</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-style: italic; color: #b89c72;'>\"Giuro solennemente di non avere buone intenzioni.\" Trascina i tuoi impegni magici per mutare il tempo.</p>", unsafe_allow_html=True)
    
    opzioni_calendario = {
        "editable": True,
        "selectable": True,
        "firstDay": 1,
        "locale": "it",
        "headerToolbar": {
            "left": "prev,next today",
            "center": "title",
            "right": "dayGridMonth,timeGridWeek"
        },
        "initialView": "dayGridMonth"
    }
    
    st.markdown("""
        <style>
        .fc { background: #1c1510 !important; color: #ffcc00 !important; font-family: 'Goudy Bookletter 1911', serif !important; border: 1px solid #8c6d3d; }
        .fc-col-header-cell { background: #2d2218 !important; color: #ffcc00 !important; font-family: 'Cinzel Decorative', serif !important; }
        .fc-daygrid-day { border: 1px solid #3d2d1d !important; }
        .fc-day-today { background: rgba(255, 204, 0, 0.15) !important; }
        .fc-button { background: #594223 !important; border: 1px solid #ffcc00 !important; color: white !important; font-family: 'MedievalSharp', cursive !important; }
        .fc-button-active { background: #ffcc00 !important; color: black !important; }
        .fc-event { border-radius: 4px !important; font-weight: bold !important; padding: 2px !important; font-family: 'Goudy Bookletter 1911', serif !important; }
        </style>
    """, unsafe_allow_html=True)
    
    risultato_cal = calendar(
        events=st.session_state.eventi_magici,
        options=opzioni_calendario,
        key="calendario_hogwarts_premium"
    )
    
    if risultato_cal.get("eventChange"):
        ev_modificato = risultato_cal["eventChange"]["event"]
        for ev in st.session_state.eventi_magici:
            if str(ev["id"]) == str(ev_modificato["id"]):


# ---------------------------------------------------------
# 3. PAGINA GESTIONE: DECRETI DIDATTICI

