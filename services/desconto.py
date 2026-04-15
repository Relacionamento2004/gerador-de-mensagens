import streamlit as st

def desconto():
    st.title('Desconto')

    motivo = st.radio(
        'Motivo do desconto:'.upper(),
        ['Rompimento', 'Instabilidade', 'Falta de acesso', 'Insatisfação', 'Outro']
    )

    if motivo == 'Rompimento':
        motivo = 'um rompimento'
        extras_motivo = st.text_input('Informe a placa/local:')
        extras_motivo = f'Placa: {extras_motivo}'
    elif motivo in ['Falta de acesso', 'Instabilidade']:
        extras_motivo = st.text_input('OS de referência:')
        extras_motivo = f'OS: {extras_motivo}'
    elif motivo == 'Insatisfação':
        extras_motivo = st.text_input('Informe o motivo do desconto:')
        extras_motivo = f'Motivo: {extras_motivo}'
    else:
        motivo = st.text_input('Informe o motivo do desconto:')
        extras_motivo = ''

    # botão só pra validar/copiar
    if st.button('Gerar mensagem', key='gerar_mensagem_desconto'):
        message = (
            f'Cliente solicitou desconto, devido a {motivo.lower()}.'
            f'\n{extras_motivo}'
        )

        st.code(message, language='text')

