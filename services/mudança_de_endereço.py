import streamlit as st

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

    # lógica da taxa
    if taxa == 'ISENTA':
        taxa_texto = 'TAXA ISENTA. Contrato renovado por +12 meses.'
    elif taxa == 'R$100,00':
        taxa_texto = 'Ciente da TAXA DE R$100,00.'
    else:
        taxa_texto = 'Ciente da TAXA DE R$100,00 EM 2X'

    informações_extras = st.radio(
        'Informações extras:'.upper(),
        ['Sim', 'Não'],
        index=1,
        key='informações_extras_fhtt'
    )

    if informações_extras == 'Sim':
        extras = st.text_area('Informações extras:\n\n').strip()
        extras = extras[0].upper() + extras[1:] if extras else ''
        extras += '.' if '.' not in extras else ''
    else:
        extras = ''

    atendimento = (
        f'{contato}'
        f'Cliente solicitou uma {serviço.lower()}.\n\n'
        f'{taxa_texto}\n\n'
    )

    if extras:
        atendimento += f'Informações extras:\n{extras}\n\n'

    atendimento += 'Ciente que a equipe responsável entrará em contato para realizar o agendamento.'

    # botão só pra validar/copiar
    if st.button('Gerar mensagem', key='gerar_mensagem_fhtt'):
        # if not contato:
        #     st.error('Por favor, informe o contato do cliente.')
        # else:
        #     st.code(atendimento, language='text')
        st.code(atendimento, language='text')