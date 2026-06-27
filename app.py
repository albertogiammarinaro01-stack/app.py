import streamlit as st

st.set_page_config(
    page_title="Value Bet Mobile",
    page_icon="🎯",
    layout="centered"
)

st.markdown("""
<style>
div.stButton > button {
    width: 100%;
    height: 3em;
    font-size: 20px;
}

[data-testid="stMetricValue"] {
    font-size: 28px;
}
</style>
""", unsafe_allow_html=True)

st.title("🎯 Value Bet Mobile")
st.caption("Ottimizzata per smartphone")

sport = st.selectbox(
    "🏆 Scegli lo sport",
    ["🎾 Tennis", "🏀 Basket", "🏓 Ping Pong"]
)

st.subheader("Inserisci i dati")

quota = st.number_input(
    "💰 Quota bookmaker",
    min_value=1.01,
    value=2.00,
    step=0.01
)

prob = st.slider(
    "📈 Probabilità stimata di vittoria (%)",
    min_value=1,
    max_value=99,
    value=55
)

if st.button("Calcola Value Bet"):

    p = prob / 100
    ev = p * quota - 1
    prob_book = 100 / quota

    st.subheader("📊 Risultati")

    st.metric(
        "Probabilità bookmaker",
        f"{prob_book:.1f}%"
    )

    st.metric(
        "Valore Atteso (EV)",
        f"{ev * 100:.2f}%"
    )

    if ev > 0:
        st.success("✅ VALUE BET TROVATA")
    else:
        st.warning("⚠️ Nessuna value bet")

    b = quota - 1
    kelly = ((b * p) - (1 - p)) / b

    st.subheader("💼 Gestione Bankroll")

    if kelly > 0:
        st.metric(
            "Stake Kelly",
            f"{kelly * 100:.1f}%"
        )
    else:
        st.write("Non scommettere secondo Kelly.")

st.markdown("---")
st.caption(f"Sport selezionato: {sport}")
