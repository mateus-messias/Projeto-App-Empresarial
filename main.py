import streamlit as st
import streamlit_authenticator as stauth
import pandas as pd

#criptografando as senhas
senhas_criptografadas = stauth.Hasher(["123456", "789012", "345678"]).generate()

#criando credenciais dos usuarios
credenciais = {"usernames": {
    "mateus@gmail.com": {"name": "Mateus", "password": senhas_criptografadas[0]},
    "joao@gmail.com": {"name": "Joao", "password": senhas_criptografadas[1]},
    "ana@gmail.com": {"name": "Ana", "password": senhas_criptografadas[2]}
}}

#criando o autenticador usando as credenciais e adicionando cookies
authenticator = stauth.Authenticate(credenciais, "credenciais_hashco", "fsyfus%$67fs76AH7", cookie_expiry_days=30)

def autenticar_usuario(authenticator):
    nome, status_autenticacao, username = authenticator.login()

    if status_autenticacao:
        return{"nome": nome, "username": username}
    elif status_autenticacao == False:
        st.error("Usuario ou senha invalidos")
    else:
        st.error("Preencha o formulario para fazer login")    

def logout(authenticator):
    authenticator.logout()

#autenticar usuario
dados_usuario = autenticar_usuario(authenticator)

if dados_usuario:
    @st.cache_data
    def carregar_dados():
        tabela = pd.read_excel('Base.xlsx')
        return tabela

    base = carregar_dados()    

    pg = st.navigation(
        {
            "Home": [st.Page("homepage.py", title="Hash$Co")],
            "Dashboards": [st.Page("dashboard.py", title="Dasboard"),st.Page("Indicadores.py")],
            "Conta": [st.Page(logout, title="Sair"), st.Page("criar_conta.py", title="Criar conta")]
        }
    )

    pg.run()