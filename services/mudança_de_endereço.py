import streamlit as st
from .utils import informações_extras, local_atendimento, copy_button

def mudança_de_endereço():
    st.title('Mudança de endereço')

    contato = st.text_input('Contato:'.upper(), placeholder='Contato do cliente', key='contato_fhtt')
    contato = f'Contato: {contato}\n' if contato != '' else contato

    serviço = st.radio(
        'Serviço:'.upper(),
        ['Mudança de endereço', 'Mudança de cômodo']
    )

    taxa = st.radio(
        'Taxa de serviço:'.upper(),
        ['ISENTA', 'R$100,00', 'R$100,00 EM 2X'],
        key='taxa_fhtt'
    )

    local = local_atendimento(id='mudança_de_endereço')

    # lógica da taxa
    if taxa == 'ISENTA':
        taxa_texto = 'TAXA ISENTA. Contrato renovado por +12 meses.'
    elif taxa == 'R$100,00':
        taxa_texto = 'Ciente da TAXA DE R$100,00.'
    else:
        taxa_texto = 'Ciente da TAXA DE R$100,00 EM 2X.'

    extras = informações_extras(id='mudança_de_endereço')

    atendimento = (
        f'{contato}'
        f'Cliente solicitou uma {serviço.lower()}.\n\n'
        f'{taxa_texto}\n'
        f'{local}\n\n'
    )

    if extras != '':
        atendimento += f'Informações extras:\n{extras}\n\n'

    atendimento += 'Ciente que a equipe responsável entrará em contato para realizar o agendamento.'

    # botão só pra validar/copiar
    if st.button('Gerar mensagem', key='gerar_mensagem_fhtt'):
        st.code(atendimento, language='text')
        # st.button('Copiar mensagem', on_click=lambda: copy_button(atendimento))
