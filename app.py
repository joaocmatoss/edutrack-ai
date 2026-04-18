

import streamlit as st

# Configuração da página (título na aba do navegador)
st.set_page_config(page_title='EduTrack AI', page_icon='')

# Título principal
st.title(' Edutrack AI')

st.sidebar.header('Menu')
menu_option = st.sidebar.radio('Navegar', ['Dashboard','Disciplinas','Tarefas'])

if menu_option == 'Dashboard':
    st.write('Bem-vindo ao seu assistente acadêmico!')
    st.info('Conecte ao Xano para ver seus dados reais.')

    col1, col2 = st.columns(2)
    col1.metric('Disciplinas Ativas', '0')
    col2.metric('Tarefas pendentes', '0')

elif menu_option == 'Disciplinas':
    st.subheader('Minhas disciplinas')
    st.write('Aqui listaremos as matérias cadastradas no backend.')

elif menu_option == 'Tarefas':
    st.subheader('Gerenciamento de Tarefas')
    st.checkbox('Exemplo: Estudar Streamlit')
