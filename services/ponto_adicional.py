import streamlit as st

def informações_extras():
    informações_extras = st.radio(
        'Informações extras:'.upper(),
        ['Sim', 'Não'],
        index=1
    )

    if informações_extras == 'Sim':
        extras = st.text_area('Informações extras:\n\n').strip()
        extras = extras[0].upper() + extras[1:] if extras else ''
        extras += '.' if '.' not in extras else ''
    else:
        extras = ''

    return extras
        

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

    extras = informações_extras()

    atendimento = (
        f'{contato}'
        f'Cliente solicitou um ponto adicional.\n\n'
        f'{taxa_texto}\n\n'
    )

    if extras:
        atendimento += f'Informações extras:\n{extras}\n\n'

    atendimento += 'Ciente que a equipe responsável entrará em contato para realizar o agendamento.'

    # botão só pra validar/copiar
    if st.button('Gerar mensagem'):
        st.code(atendimento, language='text')