# STARTSEITE (Caner)
# Wird über Home.py geöffnet: streamlit run Home.py

import streamlit as st
import layout

st.set_page_config(page_title="Home", layout="wide")

layout.stil()
layout.uhr()



st.title("Minimum Wage and Crime in Swiss Cantons", anchor=False) #, anchor=False makes the weird symbol next to the title disappear
st.write("Annette Pitch")

st.header("What you find in this app", anchor=False)



st.subheader("Analysis", anchor=False)
# Blaue Buttons direkt unter dem Untertitel (Farbe = primaryColor aus config.toml)
if st.button("Go to Analysis", type="primary"):
    st.switch_page("pages/1_Analysis.py")
st.write("To answer our main question regarding the effect of minimum wage on shoplifting we analysed the rate of persons aged 20-29 accused of shoplifting in various Swiss cantons (BFS police crime statistics, 2010-2025). The parallel trend graphs were used to check whether the cantons developed similarly before the minimum wage was introduced. The difference-in-differences (DiD) regression estimates the effect and the event study shows how the differences evolve year by year. Regarding our regression, the minimum wage reduced the rate of 20–29-year-olds accused of shoplifting by 41.2% in Neuenburg (highly statistically significant, p-value 0.0001) and by 47.1% in Basel-Stadt (highly statistically significant p-value = 0.00007) compared to the other control cantons. In Genf the effect is not statistically significant. Overall, our results suggest that a minimum wage may reduce shoplifting among young adults. ")
    

st.subheader("Interactive", anchor=False)
if st.button("Go to Interactive", type="primary"):
    st.switch_page("pages/2_Interactive.py")
st.write("Here you can choose a canton with a minimum wage and your own control cantons and check for parallel trends and the analysis yourself.  Not all cantons are available due to missing data. ")

st.subheader("Sources", anchor=False)
if st.button("Go to Sources", type="primary"):
    st.switch_page("pages/3_Sources.py")
st.write("All sources and software that have been used")
