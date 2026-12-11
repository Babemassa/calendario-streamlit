import streamlit as st
from streamlit_calendar import calendar
from datetime import datetime
import plotly.graph_objects as go
import numpy as np

# Configurazione della pagina (Deve essere SEMPRE la prima istruzione Streamlit)
st.set_page_config(
    page_title="Hogwarts Hub & Orologio Weasley",
    page_icon="🔮",
    layout="wide"
)

# Inizializzazione dello stato per salvare i dati tra le schermate
if "eventi_magici" not in st.session_state:
    st.session_state.eventi_magici = [
        {"id": 1, "title": "⚡ Compleanno di Harry Potter", "start": "2026-07-31", "end": "2026-07-31", "color": "#ffd700"},
        {"id": 2, "title": "🚂 Espresso per Hogwarts", "start": "2026-09-01T11:00:00", "end": "2026-09-01T17:00:00", "color": "#740001"},
        {"id": 3, "title": "🎃 Banchetto di Halloween", "start": "2026-10-31T18:00:00", "end": "2026-10-31T23:00:00", "color": "#e67e22"},
    ]

if "membri_weasley" not in st.session_state:
    st.session_state.membri_weasley = {
        "Molly": "Casa 🏡", "Arthur": "Lavoro 💼", "Bill": "In Viaggio 🌍",
        "Charlie": "Pericolo Mortale 🐉", "Percy": "Ministero 🏛️", 
        "George": "Negozio 🎭", "Ron": "Hogwarts 🏰", "Ginny": "Quidditch 🧹",
        "Harry": "Hogwarts 🏰"
    }

if "pagina_attiva" not in st.session_state:
    st.session_state.pagina_attiva = "🏠 Schermata Principale"

# Stile CSS Magico
st.markdown("""
    <style>
    @import url('https://googleapis.com');
    .main { background-color: #111216; color: #f0e6d2; font-family: 'Goudy Bookletter 1911', serif; }
    h1, h2, h3 { font-family: 'Cinzel Decorative', Georgia, serif !important; color: #ffd700 !important; text-align: center; }
    [data-testid="stSidebar"] { background-color: #1a1c23; border-right: 2px solid #3d3522; }
    </style>
""", unsafe_allow_html=True)

# --- SIDEBAR: NAVIGAZIONE SCHERMATE ---
st.sidebar.title("🧙‍♂️ Menu di Hogwarts")

def aggiorna_da_sidebar():
    st.session_state.pagina_attiva = st.session_state.scelta_sidebar

pagine_disponibili = ["🏠 Schermata Principale", "📅 Calendario Magico", "⚙️ Gestione Eventi"]

schermata = st.sidebar.radio(
    "Vai a:", 
    pagine_disponibili,
    key="scelta_sidebar",
    index=pagine_disponibili.index(st.session_state.pagina_attiva),
    on_change=aggiorna_da_sidebar
)

# Sincronizza la schermata corrente con lo stato della navigazione
schermata = st.session_state.pagina_attiva

# ---------------------------------------------------------
# 1. SCHERMATA PRINCIPALE: OROLOGIO CASA WEASLEY
# ---------------------------------------------------------
if schermata == "🏠 Schermata Principale":
    st.title("🕰️ L'Orologio di Casa Weasley")
    st.markdown("<p style='text-align: center; font-style: italic;'>L'orologio magico che traccia dove si trovano i membri della famiglia.</p>", unsafe_allow_html=True)
    
    # --- COLLEGAMENTO INTERNO AL CALENDARIO ---
    st.markdown("<br>", unsafe_allow_html=True)
    col_vuota1, col_bottone, col_vuota2 = st.columns([2, 3, 2])
    with col_bottone:
        if st.button("📅 Apri il Calendario Magico delle Scadenze →", use_container_width=True):
            st.session_state.pagina_attiva = "📅 Calendario Magico"
            st.rerun()
    st.markdown("<br>", unsafe_allow_html=True)

    # Costruzione dell'orologio grafico
    posizioni = ["Casa 🏡", "Hogwarts 🏰", "Lavoro 💼", "Ministero 🏛️", "Negozio 🎭", "Quidditch 🧹", "In Viaggio 🌍", "Pericolo Mortale 🐉", "Prigione ⛓️"]
    num_posizioni = len(posizioni)
    
    fig = go.Figure()
    angoli = np.linspace(0, 360, num_posizioni, endpoint=False)
    
    # Scritte del quadrante
    fig.add_trace(go.Scatterpolar(
        r=[1]*num_posizioni, theta=angoli, mode="text", text=posizioni,
        textfont=dict(size=14, color="#ffd700", family="Georgia")
    ))
    
    # Disegna le lancette dei personaggi
    for i, (membro, loc) in enumerate(st.session_state.membri_weasley.items()):
        if loc in posizioni:
            idx = posizioni.index(loc)
            ang = angoli[idx]
            fig.add_trace(go.Scatterpolar(
                r=[0, 0.75], theta=[ang, ang], mode="lines+markers+text",
                name=membro, line=dict(width=3), text=["", membro], textposition="top center"
            ))
            
    fig.update_layout(
        polar=dict(
            angularaxis=dict(showgrid=False, showticklabels=False, ticks=""),
            radialaxis=dict(showgrid=False, showticklabels=False, ticks=""),
            bgcolor="#1a1c23"
        ),
        showlegend=True, paper_bgcolor="#111216", plot_bgcolor="#111216", height=500
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Pannello rapido per modificare le posizioni
    st.markdown("### 🪄 Muovi le lancette dell'orologio")
    col1, col2 = st.columns(2)
    with col1:
        chi = st.selectbox("Seleziona un Mago/Strega:", list(st.session_state.membri_weasley.keys()))
    with col2:
        dove = st.selectbox("Nuovo Stato/Posizione:", posizioni)
        
    if st.button("Usa l'Incantesimo di Localizzazione 🪄"):
        st.session_state.membri_weasley[chi] = dove
        st.rerun()

# ---------------------------------------------------------
# 2. SCHERMATA: CALENDARIO INTERATTIVO
# ---------------------------------------------------------
elif schermata == "📅 Calendario Magico":
    st.title("🪄 Mappa del Malandrino delle Scadenze")
    st.markdown("<p style='text-align: center;'>Trascina gli eventi per spostarli nel tempo o clicca per vederne i dettagli.</p>", unsafe_allow_html=True)
    
    opzioni_calendario = {
        "editable": True,
        "selectable": True,
        "firstDay": 1,
        "locale": "it",
        "headerToolbar": {
            "left": "prev,next today",
            "center": "title",
            "right": "dayGridMonth,timeGridWeek,timeGridDay",
        },
        "initialView": "dayGridMonth",
    }
    
    risultato_cal = calendar(
        events=st.session_state.eventi_magici,
        options=opzioni_calendario,
        key="calendario_interattivo"
    )
    
    # Gestione del drag-and-drop degli eventi
    if risultato_cal.get("eventChange"):
        ev_modificato = risultato_cal["eventChange"]["event"]
        for ev in st.session_state.eventi_magici:
            if str(ev["id"]) == str(ev_modificato["id"]):
                ev["start"] = ev_modificato["start"]
                ev["end"] = ev_modificato.get("end", ev_modificato["start"])
        st.success("Orario dell'evento modificato con la magia!")
        st.rerun()
        
    if risultato_cal.get("eventClick"):
        ev_cliccato = risultato_cal["eventClick"]["event"]
        st.info(f"🔮 **Evento Selezionato:** {ev_cliccato['title']} (Inizio: {ev_cliccato['start']})")

# ---------------------------------------------------------
# 3. SCHERMATA: GESTIONE EVENTI (AGGIUNTA ED ELIMINAZIONE)
# ---------------------------------------------------------
elif schermata == "⚙️ Gestione Eventi":
    st.title("🧪 Archivio del Preside")
    st.markdown("### 📝 Crea un nuovo evento nel Registro delle Scadenze")
    
    col1, col2 = st.columns(2)
    with col1:
        titolo = st.text_input("Titolo dell'Evento:")
        data = st.date_input("Data:", datetime.now())
    with col2:
        ora = st.time_input("Ora:", datetime.now().time())
        colore = st.color_picker("Colore Magico dell'Evento", "#740001")
        
    if st.button("Registra Evento con la Piuma d'Accetta 🖋️"):
        if titolo:
            nuovo_id = max([e["id"] for e in st.session_state.eventi_magici], default=0) + 1
            st.session_state.eventi_magici.append({
                "id": nuovo_id,
                "title": titolo,
                "start": f"{data}T{ora}",
                "end": f"{data}T{ora}",
                "color": colore
            })
            st.success("Evento aggiunto al registro!")
            st.rerun()
            
    st.markdown("---")
    st.markdown("### ❌ Elimina Eventi Esistenti")
    
    if st.session_state.eventi_magici:
        for ev in st.session_state.eventi_magici:
            col_testo, col_cancella = st.columns([4, 1])
            col_testo.write(f"• **{ev['title']}** ({ev['start'].split('T')[0]})")
            if col_cancella.button("Smaterializza 💨", key=f"del_{ev['id']}"):
                st.session_state.eventi_magici = [e for e in st.session_state.eventi_magici if e["id"] != ev["id"]]
                st.success("Evento rimosso con un incantesimo Evanesco!")
                st.rerun()
    else:
        st.info("Nessun evento presente nel registro.")
