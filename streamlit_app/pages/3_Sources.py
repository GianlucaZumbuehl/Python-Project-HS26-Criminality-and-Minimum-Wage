# SEITE 4: Quellen (Caner)
# Zitierweise im Text: (Nachname, Jahr), hier die vollständigen Angaben.

import streamlit as st
import layout

st.set_page_config(page_title="Sources", layout="wide")

layout.stil()
#layout.uhr()

st.title("Sources", anchor=False)
st.write("In the text we cite sources as (Author, Year). The full references are listed below.")


# ------------------------------------------------------------
# 1. Daten
# ------------------------------------------------------------
st.header("Data", anchor=False)
# Hier Quellen ergänzen, z. B.:
st.markdown("""
- **(BFS, 2026).** "Polizeilich registrierte Beschuldigte gemäss Strafgesetzbuch nach Straftat, Kanton, Aufenthaltsgruppe, Geschlecht und Altersklasse". PUBLISHER: Bundesamt für Statistik (BfS)
- **(BFS, 2026).** "Ständige und nichtständige Wohnbevölkerung nach institutionellen Gliederungen, Staatsangehörigkeit (Kategorie), Geschlecht und Alter, 2010-2025". PUBLISHER: Bundesamt für Statistik (BfS)
""")


# ------------------------------------------------------------
# 2. Mindestlohn in den Kantonen
# ------------------------------------------------------------
st.header("Minimum wage laws", anchor=False)
st.markdown("""
- **BGE 143 I 403 (2017).** Judgment of the Swiss Federal Supreme Court 2C_774/2014 of July 21, 2017
  [in French]. http://relevancy.bger.ch/cgi-bin/JumpCGI?id=BGE-143-I-403
- **BGer 2C_28/2025 (2026).** Judgment of the Swiss Federal Supreme Court of May 12, 2026 [in German].
  http://relevancy.bger.ch/cgi-bin/JumpCGI?id=12.05.2026_2C_28/2025
- **Regierungsrat des Kantons Basel-Stadt (2023, January 25).** *Ab Mitte 2023 gilt der kantonale Mindestlohn
  auch im Detailhandel* [From mid-2023, the cantonal minimum wage also applies to retail] [Press release].
  https://www.bs.ch/medienmitteilungen/2023-ab-mitte-2023-gilt-der-kantonale-mindestlohn-auch-im-detailhandel
- **(Hayes & Cardone, 2024).** Profile of Shoplifting: Disparity Between the Practice and Prevention. https://doi.org/10.1057/sj.2015.21
- **(Grimshaw, 2014).** At work but earning less: trends in decent pay and minimum wages for young people. PUBLISHER: International Labour Organization (ILO), Geneva
- **(BFS, 2015).** "Strafurteilsstatistik 1984–2014 - Langzeitbeobachtung des Rückfalls eines Schweizer Geburtenjahrgangs". PUBLISHER: Bundesamt für Statistik (BfS)
""")


# ------------------------------------------------------------
# 3. Weitere kantonale Massnahmen (Limitations, alphabetisch nach Autor)
# ------------------------------------------------------------
st.header("Other cantonal measures", anchor=False)
st.markdown("""
- **Agence télégraphique suisse (2017, January 19).** Neuchâtel réduit l'aide sociale des jeunes adultes
  [Neuchâtel cuts social assistance for young adults]. *Le Matin*.
  https://www.lematin.ch/story/neuchatel-reduit-l-aide-sociale-des-jeunes-adultes-918391278191
- **Le News (2020, November 2).** *Covid: Geneva goes into semi-lockdown*.
  https://lenews.ch/2020/11/02/covid-geneva-goes-into-semi-lockdown/
- **Revello, S. (2021, March 7).** A Genève, l'aide d'urgence pour les plus précaires triomphe
  [In Geneva, emergency aid for the most precarious triumphs]. *Le Temps*.
  https://www.letemps.ch/suisse/geneve-laide-durgence-plus-precaires-triomphe
""")


# ------------------------------------------------------------
# 4. Software (alphabetisch nach Autor)
# ------------------------------------------------------------
st.header("Software", anchor=False)
st.markdown("""
- **Harris, C. R. et al. (2020).** Array programming with NumPy. *Nature*, 585, 357–362.
- **Hunter, J. D. (2007).** Matplotlib: A 2D Graphics Environment. *Computing in Science & Engineering*, 9(3), 90–95.
- **McKinney, W. (2010).** Data Structures for Statistical Computing in Python.
  *Proceedings of the 9th Python in Science Conference*, 56–61.
- **Seabold, S. & Perktold, J. (2010).** statsmodels: Econometric and Statistical Modeling with Python.
  *Proceedings of the 9th Python in Science Conference*, 92–96.
- **Streamlit (2026).** Streamlit: A faster way to build and share data apps. https://streamlit.io
- **Van Rossum, G. & Drake, F. L. (2009).** *Python 3 Reference Manual.* Scotts Valley, CA: CreateSpace.
""")


layout.footer()
