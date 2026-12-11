# --- INIZIALIZZAZIONE STATO NAVIGAZIONE ---
# Gestisce la pagina attiva in modo da poterla cambiare tramite pulsanti o link interni
if "pagina_attiva" not in st.session_state:
    st.session_state.pagina_attiva = "🏠 Schermata Principale"

# --- SIDEBAR: NAVIGAZIONE SCHERMATE ---
st.sidebar.title("🧙‍♂️ Menu di Hogwarts")

# Funzione per aggiornare la pagina quando si usa la sidebar
def aggiorna_da_sidebar():
    st.session_state.pagina_attiva = st.session_state.scelta_sidebar

schermata = st.sidebar.radio(
    "Vai a:", 
    ["🏠 Schermata Principale", "📅 Calendario Magico", "⚙️ Gestione Eventi"],
    key="scelta_sidebar",
    index=["🏠 Schermata Principale", "📅 Calendario Magico", "⚙️ Gestione Eventi"].index(st.session_state.pagina_attiva),
    on_change=aggiorna_da_sidebar
)

# Sincronizza la variabile globale con lo stato
schermata = st.session_state.pagina_attiva

# ---------------------------------------------------------
# 1. SCHERMATA PRINCIPALE: OROLOGIO CASA WEASLEY
# ---------------------------------------------------------
if schermata == "🏠 Schermata Principale":
    st.title("🕰️ L'Orologio di Casa Weasley")
    st.markdown("<p style='text-align: center; font-style: italic;'>L'orologio magico che traccia dove si trovano i membri della famiglia.</p>", unsafe_allow_html=True)
    
    # --- COLLEGAMENTO MAGICO AL CALENDARIO ---
    st.markdown("<br>", unsafe_allow_html=True)
    col_vuota1, col_bottone, col_vuota2 = st.columns([2, 3, 2])
    with col_bottone:
        # Pulsante stilizzato per saltare al calendario
        if st.button("📅 Apri il Calendario Magico delle Scadenze →", use_container_width=True):
            st.session_state.pagina_attiva = "📅 Calendario Magico"
            st.rerun()
    st.markdown("<br>", unsafe_allow_html=True)

    # (Qui continua il codice dell'orologio Plotly come definito in precedenza...)
    posizioni = ["Casa 🏡", "Hogwarts 🏰", "Lavoro 💼", "Ministero 🏛️", "Negozio 🎭", "Quidditch 🧹", "In Viaggio 🌍", "Pericolo Mortale 🐉", "Prigione ⛓️"]
    num_posizioni = len(posizioni)
    
    import plotly.graph_objects as go
    fig = go.Figure()
    angoli = np.linspace(0, 360, num_posizioni, endpoint=False)
    
    fig.add_trace(go.Scatterpolar(
        r=[1]*num_posizioni, theta=angoli, mode="text", text=posizioni,
        textfont=dict(size=14, color="#ffd700", family="Georgia")
    ))
    
    for i, (membro, loc) in enumerate(st.session_state.membri_weasley.items()):
        if loc in posizioni:
            idx = posizioni.index(loc)
            ang = angoli[idx]
            fig.add_trace(go.Scatterpolar(
                r=[0, 0.75], theta=[ang, ang], mode="lines+markers+text",
                name=membro, line=dict(width=3), text=["", membro], textposition="top center"
            ))
            
    fig.update_layout(
        polar=dict(angularaxis=dict(showgrid=False, showticklabels=False, ticks=""), radialaxis=dict(showgrid=False, showticklabels=False, ticks=""), bgcolor="#1a1c23"),
        showlegend=True, paper_bgcolor="#111216", plot_bgcolor="#111216", height=500
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Pannello rapido per cambiare posizione
    st.markdown("### 🪄 Muovi le lancette dell'orologio")
    col1, col2 = st.columns(2)
    with col1:
        chi = st.selectbox("Seleziona un Mago/Strega:", list(st.session_state.membri_weasley.keys()))
    with col2:
        dove = st.selectbox("Nuovo Stato/Posizione:", posizioni)
        
    if st.button("Usa l'Incantesimo di Localizzazione 🪄"):
        st.session_state.membri_weasley[chi] = dove
        st.rerun()

