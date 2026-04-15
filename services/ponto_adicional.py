import streamlit as st
from .utils import informações_extras, local_atendimento, copy_button

def ponto_adicional():
    st.title('Ponto Adicional')

    contato = st.text_input('Contato:'.upper(), placeholder='Contato do cliente')
    contato = f'Contato: {contato}\n' if contato != '' else contato

    taxa = st.radio(
        'Taxa de serviço:'.upper(),
        ['100,00 + 3,00 a metragem do cabo', 'ISENTA']
    )

    # lógica da taxa
    if taxa == 'ISENTA':
        taxa_texto = 'TAXA ISENTA devido ao plano.'
    else:
        taxa_texto = 'Ciente da taxa de R$100,00 + R$3,00 a metragem do cabo.'

    local = local_atendimento(id='ponto_adicional')

    extras = informações_extras(id='ponto_adicional')

    atendimento = (
        f'{contato}'
        f'Cliente solicitou um ponto adicional.\n\n'
        f'{taxa_texto}\n'
        f'{local}\n\n'
    )

    if extras:
        atendimento += f'Informações extras:\n{extras}\n\n'

    atendimento += 'Ciente que a equipe responsável entrará em contato para realizar o agendamento.'

    # botão só pra validar/copiar
    if st.button('Gerar mensagem', key='gerar_mensagem_ponto_adicional'):
        st.code(atendimento, language='text')
        # st.button('Copiar mensagem', on_click=lambda: copy_button(atendimento))

    