# SEITE 4: Quellen (Caner)
# Zitierweise im Text: (Nachname, Jahr), hier die vollständigen Angaben.

import streamlit as st
import layout

st.set_page_config(page_title="Sources", layout="wide")

layout.stil()
layout.uhr()

st.title("Sources", anchor=False)
st.write("In the text we cite sources as (Author, Year). The full references are listed below.")


# ------------------------------------------------------------
# 1. Daten
# ------------------------------------------------------------
st.header("Data", anchor=False)
# Hier Quellen ergänzen, z. B.:
# st.markdown("""
# - **Autor (Jahr).** Titel. Ort: Verlag.
# """)


# ------------------------------------------------------------
# 2. Mindestlohn in den Kantonen
# ------------------------------------------------------------
st.header("Minimum wage laws", anchor=False)
# Hier Quellen ergänzen (gleicher Aufbau wie bei Software)


# ------------------------------------------------------------
# 3. Software (alphabetisch nach Autor)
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