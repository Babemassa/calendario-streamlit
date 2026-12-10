import streamlit as st
from streamlit_calendar import calendar
import requests
from icalendar import Calendar

st.set_page_config(page_title="Calendario Gruppo", layout="wide")
st.title("📅 Impegni del Gruppo")

# --- INSERISCI QUI I LINK DEL GRUPPO ---
# Ti basta aggiungere o togliere righe in questo elenco
MEMBRI = [
    {"nome": "Barbara", "url": "https://calendar.google.com/calendar/ical/barbara.massardi%40gmail.com/private-be11f4d8a6ab9fe8e8768cbea441590a/basic.ics", "colore": "#FF5733"},
    {"nome": "Giulia", "url": "INCOLLA_QUI_IL_LINK_ICS_DI_GIULIA", "colore": "#33C1FF"},
]

eventi_totali = []

for membro in MEMBRI:
    if "http" in membro["url"]:
        try:
            # Scarica i dati dal link di Google Calendar
            risposta = requests.get(membro["url"])
            cal = Calendar.from_ical(risposta.content)
            
            for componente in cal.walk():
                if componente.name == "VEVENT":
                    titolo = str(componente.get('summary', 'Impegno'))
                    inizio = componente.get('dtstart').dt.isoformat()
                    fine = componente.get('dtend').dt.isoformat()
                    
                    eventi_totali.append({
                        "title": f"[{membro['nome']}] {titolo}",
                        "start": inizio,
                        "end": fine,
                        "backgroundColor": membro["colore"],
                        "borderColor": membro["colore"]
                    })
        except Exception:
            st.error(f"Errore nel caricamento del calendario di {membro['nome']}")

# Mostra il calendario
calendar(events=eventi_totali, options={"initialView": "timeGridWeek", "locale": "it"})