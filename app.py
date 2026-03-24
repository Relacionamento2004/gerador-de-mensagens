import streamlit as st
from services.mudança_de_endereço import mudança_de_endereço
from services.ponto_adicional     import ponto_adicional

st.set_page_config(
    page_title='Gerador de mensagens'
)
tab1, tab2 = st.tabs(["Mudança de Endereço", "Ponto adicional"])

with tab1:
    mudança_de_endereço()
with tab2:
    ponto_adicional()