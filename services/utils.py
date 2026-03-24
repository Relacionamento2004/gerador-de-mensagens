import streamlit as st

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
        