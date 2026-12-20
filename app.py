import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Metaverso Quiroz", layout="wide")

URL_METAVERSO = "https://hernanquiroz.github.io/Metaverso3D-UD/"

st.title("Metaverso Quiroz")
st.link_button("🥽 Abrir en pantalla completa (para gafas VR)", URL_METAVERSO)

components.iframe(URL_METAVERSO, height=700, scrolling=False)

st.caption("Diseño Vibe Coding por Ing. Hernán Quiroz")
