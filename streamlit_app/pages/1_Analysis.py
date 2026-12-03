# SEITE 1: Resultate und Diskussion
# Starten im Terminal:
#   cd streamlit_app
#   streamlit run Home.py

import streamlit as st
import pandas as pd
import funktionen as f
import layout

st.set_page_config(page_title="Analysis", layout="wide")

layout.stil()
# layout.uhr()

df = f.daten_laden()


# Grafik zentriert anzeigen. "mitte" = Breite der mittleren Spalte (links und rechts je 1)
def zeige_grafik(fig, mitte=10):
    links, spalte, rechts = st.columns([1, mitte, 1])
    spalte.pyplot(fig)


# Ausgewählter Mindestlohn-Kanton hellblau markieren (wie auf Seite 2)
st.markdown("""
<style>
.st-key-kanton_auswahl button[data-selected="true"],
.st-key-kanton_auswahl [data-testid="stBaseButton-pillsActive"] {
    background-color: #d6e0f5 !important;
    border-color: #0028A5 !important;
}
.st-key-kanton_auswahl button[data-selected="true"] * {
    color: #000000 !important;
}
</style>
""", unsafe_allow_html=True)


st.title("Our Analysis", anchor=False)


# ------------------------------------------------------------
# 1. Hintergrund und Forschungsfrage
# ------------------------------------------------------------
st.header("1. Background and Research Question", anchor=False)

st.subheader("Minimum Wages in Switzerland", anchor=False)
st.markdown("""
Switzerland is a federal state with the principle of subsidiarity. This means that tasks
not explicitly assigned to a higher level of government fall to the next lower level.
One of these areas is minimum wage. In Switzerland there is no national minimum wage.

But the cantons of Neuenburg, Jura, Tessin, Genf and Basel-Stadt have introduced their
own minimum wages. Recently it has also become more common that municipalities set their
own minimum wages, for example Luzern since January 2026 and Zürich, where the policy will
be implemented starting in January 2027. In Switzerland minimum wages are new political
territory, and courts have only recently clarified their legality, for cantons in 2017
(BGE 143 I 403, 2017) and municipalities in May 2026 (BGer 2C_28/2025, 2026).

Interestingly, minimum wages in Switzerland are seen as an interference with economic
freedom, which is generally not permitted. Therefore, minimum wages are only allowed as a
social policy measure: while they can be used to combat poverty, they cannot be employed as
an economic policy instrument to regulate wages. This means they must be set at a relatively
low level.
""")

st.subheader("Why Shoplifting?", anchor=False)
st.markdown("""
People in the low-wage sector who struggle with the high cost of living in Switzerland
should benefit most from this. We therefore asked ourselves how this effect could be
measured. We decided to analyse the effect of an introduction of minimum wage policies on
shoplifting rates because this is a crime that often happens spontaneously, and often
relates to everyday consumer goods.
(Hayes & Cardone, 2024)
""")

st.subheader("Research Question", anchor=False)
st.markdown("""
Our analysis only includes data for people between the ages of twenty and twenty-nine
because young workers account for a disproportionate share of all low-wage workers.
(Grimshaw, 2014)

This leads us to our research question: **Do minimum wages influence shoplifting by
20- to 29-year-olds?**
""")


# ------------------------------------------------------------
# 2. Daten und Data Cleaning
# ------------------------------------------------------------
st.divider()  # feine Linie vor jedem neuen Abschnitt
st.header("2. Data and Data Cleaning", anchor=False)
st.markdown("""
Switzerland publishes yearly crime data publicly online on the webpage of the Federal
Statistical Office (FSO / BFS) since 2010. The data from the BFS has the advantage that it
is published for cantons separately but with the same standards, so that the data is easily
comparable. This presents an opportunity to look at all shoplifting crime data for Switzerland.

To make it more reasonable to compare the different cantons, it is necessary to look at the
accused rate rather than the absolute number of people, because the cantons vary greatly in
size. This data, like almost all thinkable socio-economic data, is also published on the BFS
website on a yearly basis.

The BFS does not publish any number of accused persons that is lower than 5. Since some small
cantons do not have many shoplifting cases, this causes N/As in the dataset, which makes it
necessary to omit cantons where there are not enough data points.

Since convictions are subject to a serious time-lag, as it can take years between crime and
conviction (BFS, 2015), it is more appropriate to use
accusations for a time-critical analysis like a Difference-in-Differences.
""")


# ------------------------------------------------------------
# 3. Ausgewählte Kantone
# ------------------------------------------------------------
st.divider()  # feine Linie vor jedem neuen Abschnitt
st.header("3. Selected Cantons", anchor=False)
st.markdown("""
Of the cantons that have introduced a minimum wage, three did not have to be omitted for the
reason discussed in "Data and Data Cleaning": Neuenburg, Genf and Basel-Stadt.

For the control cantons it was essential to look at parallel trends for all eligible cantons
that were not omitted. The omitted cantons are: Appenzell Ausserrhoden, Appenzell Innerrhoden,
Glarus, Graubünden, Jura, Nidwalden, Obwalden, Schaffhausen, Schwyz, Tessin, Uri and Zug.

Looking at the remaining cantons, we found that not all of the "non-treatment" cantons were
suitable as control cantons, since they did not satisfy the necessary parallel trend
assumption. Thus, these cantons had to be dropped, so that the Difference-in-Differences
analysis would only be done on eligible control cantons. The table shows the final selection.
""")

# Übersicht aus den Einstellungen in funktionen.py (nur Anzeige)
uebersicht = pd.DataFrame({
    "Canton with minimum wage": list(f.EINFUEHRUNG),
    "Introduced": list(f.EINFUEHRUNG.values()),
    "First full year": list(f.ERSTES_VOLLES_JAHR.values()),
    "Control cantons": [", ".join(f.KONTROLLEN[k]) for k in f.EINFUEHRUNG],
})
st.table(uebersicht.style.hide(axis="index"))  # einfache Tabelle ohne Index

# ------------------------------------------------------------
# 4. Parallel Trends
# ------------------------------------------------------------
st.divider()  # feine Linie vor jedem neuen Abschnitt
st.header("4. Parallel Trends", anchor=False)
st.markdown("""
For Difference-in-Differences to be a valid analysis to establish a counterfactual, the
assumption of "parallel trends" must hold. This means we have to assume that if the treatment
group had not received the treatment, it would have followed the same development as the
control group. Proving this is not possible due to the unobservable nature of the
counterfactual, but if the pre-treatment trends are approximately parallel, this makes our
analysis more believable.

For visualizing the pre-trends we used three different graphs. The first graph shows the
log accused rates over time, so that we do not compare differences in percentage points but
rather percentages. In the second graph, the development of each canton is normalized to 0 in
the first year (2010), to compare the changes from the same starting point. The third graph
compares the canton with minimum wage to the average of its control cantons.

Comparing the parallel trends for the different available cantons, you will be able to see
that there are high fluctuations in shoplifting accusations, making it hard to confidently
argue for which pairs the parallel trend assumption is credible. We argue that for the pairs
shown in the table in section 3 the assumption is most satisfied, making them eligible for
Difference-in-Differences analysis.
""")

# Mindestlohn-Kanton einmal auswählen, gilt für Abschnitt 4 und 5
kanton = st.pills("Choose canton with minimum wage", options=list(f.EINFUEHRUNG),
                  selection_mode="single", default="Neuenburg", key="kanton_auswahl")
if kanton is None:
    st.info("Please choose a canton with minimum wage.")
else:
    kontrollen = f.KONTROLLEN[kanton]
    zeige_grafik(f.grafik_trends_log(df, kanton, kontrollen))
    zeige_grafik(f.grafik_trends(df, kanton, kontrollen))
    zeige_grafik(f.grafik_trends_durchschnitt(df, kanton, kontrollen))


# ------------------------------------------------------------
# 5. Difference-in-Differences und Event Study
# ------------------------------------------------------------
st.divider()  # feine Linie vor jedem neuen Abschnitt
st.header("5. Difference-in-Differences and Event Study", anchor=False)

# Gleicher Kanton wie in Abschnitt 4
if kanton is not None:
    st.caption(f"Results for {kanton} (selection in section 4).")

    st.subheader("DiD Analysis", anchor=False)
    st.markdown("The Difference-in-Differences analysis approximates the causal effect of the policy "
                "change by comparing what happened to the counterfactual. Because the counterfactual "
                "is not observable, it is estimated by assuming that it would have developed the same "
                "way the control group did.")
    zeige_grafik(f.grafik_did(df, kanton, kontrollen))

    # Tabelle wie auf Seite 2: Zahlen formatieren, Schrift grösser, ohne Index
    st.subheader("Regression Table", anchor=False)
    tabelle = f.did_tabelle(df, kanton, kontrollen)
    st.table(
        tabelle.style
        .format({"β3 (log)": "{:.3f}", "Std. error": "{:.3f}", "p-value": "{:.5f}",
                 "R²": "{:.3f}", "Effect in %": "{:.1f}", "N": "{:d}"})
        .set_properties(**{"font-size": "1.2rem"})
        .hide(axis="index")
    )
    st.caption("Standard errors: HC1 (robust).")

    st.subheader("Event Study", anchor=False)
    st.markdown("While the DiD analysis gives one average effect for the whole period, the event study "
                "shows the difference between the minimum wage canton and the control cantons for each "
                "year, relative to the last year before the introduction. This allows us to check whether "
                "the difference was close to zero before the introduction and when an effect appears.")
    zeige_grafik(f.grafik_event_study(df, kanton, kontrollen))


# ------------------------------------------------------------
# 6. Resultate
# ------------------------------------------------------------
st.divider()  # feine Linie vor jedem neuen Abschnitt
st.header("6. Results", anchor=False)
st.markdown("""
For Neuenburg and Basel-Stadt the regression produces a negative β3. The estimated effect is
 −41.2% for Neuenburg (p-value 0.0001) and −47.1% for Basel-Stadt (p-value 0.00007),
so both results are statistically significant at the 1% level. For Genf the β3 is positive,
whilst the p-value is 0.69, making it highly insignificant.

The event study shows that, relative to the reference year, the difference between the
minimum wage canton and the control cantons centres around zero before the policy
introduction for Neuenburg and Basel-Stadt. After the introduction, the difference clearly
deviates from zero for these two cantons. For Genf we cannot observe such an effect.
""")


# ------------------------------------------------------------
# 7. Diskussion
# ------------------------------------------------------------
st.divider()  # feine Linie vor jedem neuen Abschnitt
st.header("7. Discussion", anchor=False)
st.markdown("""
For the two significant cantons Neuenburg and Basel-Stadt we get similar negative β3 values
that are highly statistically significant. This suggests that the introduction of a minimum
wage policy in these cantons may have contributed to a decline in their shoplifting rates
for 20- to 29-year-olds.

The data of Genf tells us a different story. After the introduction of the minimum wage, 
the shoplifting rate among 20–29-year-olds doesn’t really drop. Rather, in 2022 and 2023 
it raises over the pre-policy level, uur estimate accordingly is positive. But also far from significant, there could be many possible reasons. One possible explanation is that the minimum wage simply
had no effect in Genf. Another is that the introduction coincided with pandemic measures, as 
discussed in the limitations.
""")


# ------------------------------------------------------------
# 8. Limitationen
# ------------------------------------------------------------
st.divider()  # feine Linie vor jedem neuen Abschnitt
st.header("8. Limitations", anchor=False)
st.markdown("""
We argued that the parallel trend assumption holds for the selected control cantons by
looking at the pre-trends. But because of strong year-to-year fluctuations in the data and
the small number of cases in some cantons, this was generally difficult. It should therefore
be questioned whether this assumption holds. We recommend running these regressions on a
larger dataset, for example from the US, where different states introduced minimum wages at
different times.

Additionally, our estimator captures not only the effect of the minimum wage, but also any
other canton-specific changes that came into effect at the same time. This is the case in
Neuenburg and Genf.

In Neuenburg in 2017 the social assistance for 18- to 34-year-olds was reduced
(Agence télégraphique suisse, 2017).
This change hit the target group at a similar time as the introduction of the minimum wage.
It probably favoured shoplifting and led to a potential underestimation of our minimum wage
effect.

The Covid-19 pandemic affected all cantons in 2020 and 2021. 
So pandemic policies may have influenced shoplifting in both the treatment and the control 
cantons. The measures were partly national and cantonal, and we didn’t examine them in detail for 
each canton.  
Only for Genf did we take a deeper look. The minimum wage came into force on
1 November 2020. Already on the following day, Genf entered a semi-lockdown and closed 
restaurants and all non-essential shops (Le News, 2020). Additionally, in 2021 workers in 
precarious employment received cantonal compensation for their loss of income during the 
pandemic (Revello, 2021). We cannot control for these pandemic policies, so they may bias our estimates
in either direction. Therefore our results should be interpreted with caution.

In Basel-Stadt, we found no other measures specifically targeting young adults. But it should
be noted that the minimum wage in the retail sector was only implemented in July 2023, so the
effect may be delayed (Regierungsrat Basel-Stadt, 2023).
This is consistent with the continuous decline.

Something that we also did not regard in our analysis is that generally with statistics on crime there is always unreported cases that are disregarded that might differ significantly from the cases that are represented in the data. This would skew or findings of the effect.

Apart from the internal validity, the external validity is also questionable. We explicitly
decided to only analyse data for the age group of 20- to 29-year-olds because we assumed that
they would be impacted more heavily by the introduction of such a law than other age groups.
Because of this, we cannot generalise the potential effect to the general population or to
other age groups. Additionally, we argue that Switzerland has a different social security
system than other countries. Because of this, our results for Switzerland are not
necessarily generalisable to other countries.


""")
# TODO Basel-Stadt: Detailhandel ab Juli 2023 in der Medienmitteilung prüfen


layout.footer()
