import streamlit as st
from pyperclip import copy

def informações_extras(id:str):
    informações_extras = st.radio(
        'Informações extras:'.upper(),
        ['Sim', 'Não'],
        index=1,
        key=f'extras_{id}_radio'
    )

    if informações_extras == 'Sim':
        extras = st.text_area('Informações extras:\n\n', key=f'extras_{id}').strip()
        extras = extras[0].upper() + extras[1:] if extras else ''
        if extras != '':
            extras += '.' if '.' not in extras else ''
    else:
        extras = ''

    return extras

def local_atendimento(id:str):
    local_atendimento = st.radio(
        'Local de atendimento:'.upper(),
        ['Chat', 'Telefone', 'Loja'],
        index=0,
        key=f'local_{id}_radio'
    )

    if local_atendimento != 'Loja':
        local_atendimento = f'Feito por {local_atendimento.lower()}'
    else:
        local_atendimento = f'Feito em {local_atendimento.lower()}'
        
    local_atendimento += '.' if '.' not in local_atendimento else ''

    return local_atendimento

def copy_button(content:str):
    copy(content)