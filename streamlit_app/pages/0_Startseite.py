# STARTSEITE (Caner)
# Wird über Home.py geöffnet: streamlit run Home.py

import streamlit as st
import layout

st.set_page_config(page_title="Home", layout="wide")

layout.stil()
#layout.uhr()




st.title("Minimum Wage and Crime in Swiss Cantons", anchor=False)  # anchor=False: kein Link-Symbol neben dem Titel

# Hauptfrage grösser als normaler Text
st.markdown("<p style='font-size: 1.5rem; font-weight: 700; margin-top: 2rem;'>Do minimum wages make people steal less?</p>",
            unsafe_allow_html=True)

st.markdown("""
This question is not as trivial as one might think. On the one hand, minimum wages could
increase wages and therefore decrease crime. On the other hand, the introduction of minimum
wages could decrease labour demand, therefore decrease employment and thus increase crime.

Switzerland offers a unique setup for a natural experiment: crime and socio-economic data
are publicly available online, and different cantons have different minimum wage laws.
This allows us to not only look at correlation, but to try to establish a causal
relationship between the introduction of minimum wage laws and crime.
""")


# ------------------------------------------------------------
# Hauptresultate als Zahlen
# ------------------------------------------------------------
st.divider()  # feine Linie vor jedem neuen Abschnitt
st.header("Main Results", anchor=False)

# Zahlen der Kennzahlen etwas kleiner (Standard ist sehr gross)
st.markdown("""
<style>
[data-testid="stMetricValue"] {font-size: 2rem !important;}
</style>
""", unsafe_allow_html=True)

zahl1, zahl2, zahl3 = st.columns(3)

zahl1.metric("Neuenburg", "−41.2 %")
zahl1.caption("p-value 0.0001 · statistically significant")

zahl2.metric("Basel-Stadt", "−47.1 %")
zahl2.caption("p-value 0.00007 · statistically significant")

zahl3.metric("Genf", "+17.6 %")
zahl3.caption("p-value 0.69 · not statistically significant")

st.caption("Change in the rate of 20- to 29-year-olds accused of shoplifting after the "
           "introduction of the minimum wage, compared to the control cantons (DiD).")


# ------------------------------------------------------------
# Übersicht über die Seiten: drei Karten nebeneinander
# ------------------------------------------------------------
st.divider()  # feine Linie vor jedem neuen Abschnitt
st.header("What you find in this app", anchor=False)

# Buttons etwas kleiner als Standard
st.markdown("""
<style>
[data-testid="stBaseButton-primary"] {min-height: 2rem !important; padding: 0.2rem 0.75rem !important;}
[data-testid="stBaseButton-primary"] p {font-size: 0.9rem !important;}
</style>
""", unsafe_allow_html=True)

links, mitte, rechts = st.columns(3)

with links:
    with st.container(border=True):  # Rahmen um die Karte
        st.subheader("Analysis", anchor=False)
        st.markdown("""
We analysed the rate of persons aged 20–29 accused of shoplifting in various Swiss
cantons (BFS police crime statistics, 2010–2025). Parallel trend graphs check whether
the cantons developed similarly before the minimum wage was introduced. The
difference-in-differences (DiD) regression estimates the effect, and the event study
shows how the difference evolves year by year. Overall, our results suggest that a
minimum wage may reduce shoplifting among young adults.
""")
        # Blauer Button am Schluss der Karte (Farbe = primaryColor aus config.toml)
        if st.button("Go to Analysis", type="primary"):
            st.switch_page("pages/1_Analysis.py")

with mitte:
    with st.container(border=True):
        st.subheader("Interactive", anchor=False)
        st.markdown("""
Choose a canton with a minimum wage and your own control cantons, check the parallel
trends and run the analysis yourself. Not all cantons are available due to missing data.
""")
        # Blauer Button am Schluss der Karte (Farbe = primaryColor aus config.toml)
        if st.button("Go to Interactive", type="primary"):
            st.switch_page("pages/2_Interactive.py")

with rechts:
    with st.container(border=True):
        st.subheader("Sources", anchor=False)
        st.markdown("All sources and software we used.")
        # Blauer Button am Schluss der Karte (Farbe = primaryColor aus config.toml)
        if st.button("Go to Sources", type="primary"):
            st.switch_page("pages/3_Sources.py")

layout.footer()