import streamlit as st
import pandas as pd
import math
import uuid
from datetime import datetime

# --- CONFIGURAZIONE E STILE ---
st.set_page_config(page_title="Titanium Sentinel v18.0 - Sales Engine", layout="wide")

# CSS personalizzato per riflettere l'identità visiva (Gold & Cyan) [cite: 82, 83, 86]
st.markdown("""
    <style>
    .main { background-color: #0e1117; color: #ffffff; }
    .stMetric { background-color: #1f2937; padding: 15px; border-radius: 10px; border: 1px solid #b8860b; }
    </style>
    """, unsafe_allow_html=True)

# --- LOGICA COMMERCIALE (Nuova) ---
PACKAGES = {
    "ENTRY": {"price": 199, "desc": "Analisi Base ISO 9001", "limit": 5000},
    "PRO": {"price": 499, "desc": "Full Forensic Suite + AML", "limit": 15000},
    "ENTERPRISE": {"price": 999, "desc": "Total Compliance ISO 27001", "limit": float('inf')}
}

def suggest_package(vr_value):
    """Suggerisce un pacchetto in base al valore di rischio (VR) calcolato [cite: 317]"""
    if vr_value <= PACKAGES["ENTRY"]["limit"]:
        return "ENTRY", PACKAGES["ENTRY"]["price"]
    elif vr_value <= PACKAGES["PRO"]["limit"]:
        return "PRO", PACKAGES["PRO"]["price"]
    else:
        return "ENTERPRISE", PACKAGES["ENTERPRISE.price"]

# --- SIDEBAR (Licenza e Stato) ---
st.sidebar.title("🛡️ CONTROL PANEL")
st.sidebar.info(f"AUDITOR: David Zucchelli") # [cite: 99]
st.sidebar.markdown("---")

# --- MAIN INTERFACE ---
st.title("🛡️ TITANIUM SENTINEL | BUSINESS ENGINE")
st.write("Analisi Forense e Simulazione Vendite Pacchetti Compliance")

# Simulazione Caricamento Documento
uploaded_file = st.file_uploader("Trascina qui il documento per l'audit", type=['pdf', 'docx', 'jpg'])

if uploaded_file:
    # 1. Simulazione calcolo VR (Risk Value) basato sulla tua logica originale [cite: 317]
    # In una versione reale, qui chiameresti HFLSEngine.analyze(text)
    simulated_hits = 15 # Esempio di keyword trovate
    vr_calculated = 2000.0 * (math.log(simulated_hits + 1) + 1) # [cite: 317]
    
    pkg_name, pkg_price = suggest_package(vr_calculated)

    # 2. Visualizzazione Risultati Analisi [cite: 113]
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Valore di Rischio (VR)", f"€ {vr_calculated:,.2f}")
    with col2:
        st.metric("Pacchetto Consigliato", pkg_name)
    with col3:
        st.metric("Prezzo Listino", f"€ {pkg_price}")

    st.markdown("---")
    
    # 3. SEZIONE VENDITE (Simulazione Prossime Entrate)
    st.subheader("📈 Simulazione Pipeline Vendite")
    
    # Creiamo dati fittizi per simulare il miglioramento nel tempo
    data = {
        "Data": [datetime.now().strftime("%Y-%m-%d") for _ in range(5)],
        "Case ID": [uuid.uuid4().hex[:8].upper() for _ in range(5)], # [cite: 154]
        "Pacchetto": ["ENTRY", "PRO", "ENTERPRISE", "PRO", "ENTRY"],
        "Prezzo": [199, 499, 999, 499, 199]
    }
    df = pd.DataFrame(data)
    
    st.table(df)
    
    total_revenue = df["Prezzo"].sum()
    st.success(f"**Fatturato Potenziale Stimato: € {total_revenue}**")

    # 4. Azione Correttiva (ISO 9001 CAPA) [cite: 97]
    if st.button("Genera Preventivo per Cliente"):
        st.balloons()
        st.write(f"Preventivo generato per il pacchetto {pkg_name} a € {pkg_price}.")