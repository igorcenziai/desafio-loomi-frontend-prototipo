import streamlit as st
import requests
import uuid
from requests.exceptions import RequestException, Timeout
import os

# --- Configuração da página ---
st.set_page_config(page_title="Protótipo Streamlit", layout="wide")



BASE_API = os.getenv("BASE_API", "http://localhost:8000")
CHAT_API = os.getenv("CHAT_API", "http://localhost:3000")

print(f"BASE_API: {BASE_API}")
print(f"CHAT_API: {CHAT_API}")

# --- Inicializações de sessão ---
if "access_token" not in st.session_state:
    st.session_state["access_token"] = None
if "session_id" not in st.session_state:
    st.session_state["session_id"] = str(uuid.uuid4())
if "chat_history" not in st.session_state:
    st.session_state["chat_history"] = []
if "loading" not in st.session_state:
    st.session_state["loading"] = False
if "menu" not in st.session_state:
    st.session_state["menu"] = "Login"

# --- Funções de API ---
def login(username, password):
    try:
        resp = requests.post(f"{BASE_API}/login/", json={"username": username, "password": password}, timeout=30)
        resp.raise_for_status()
        return resp.json().get("access")
    except requests.HTTPError:
        st.error("Usuário ou senha incorretos")
    except Timeout:
        st.error("Tempo de conexão esgotado")
    except RequestException as e:
        st.error(f"Erro de conexão: {e}")
    return None

def criar_usuario(username, email, password):
    try:
        resp = requests.post(f"{BASE_API}/users/", json={"username": username, "email": email, "password": password}, timeout=30)
        resp.raise_for_status()
        return resp.status_code == 201
    except requests.HTTPError:
        st.error("Erro ao criar usuário: dados inválidos ou já existentes")
    except Timeout:
        st.error("Tempo de conexão esgotado")
    except RequestException as e:
        st.error(f"Erro de conexão: {e}")
    return False

def enviar_chat(session_id, question):
    try:
        resp = requests.post(f"{CHAT_API}/chat/ask", json={"sessionId": session_id, "question": question}, timeout=120)
        resp.raise_for_status()
        return resp.json()
    except requests.HTTPError:
        st.error("Erro ao enviar pergunta")
    except Timeout:
        st.error("Tempo de conexão esgotado")
    except RequestException as e:
        st.error(f"Erro de conexão: {e}")
    return None

def listar_tintas(token):
    headers = {"Authorization": f"Bearer {token}"}
    try:
        resp = requests.get(f"{BASE_API}/tintas/", headers=headers, timeout=5)
        resp.raise_for_status()
        return resp.json()
    except requests.HTTPError:
        st.error("Erro ao buscar tintas")
    except Timeout:
        st.error("Tempo de conexão esgotado")
    except RequestException as e:
        st.error(f"Erro de conexão: {e}")
    return []

def criar_tinta(token, tinta):
    headers = {"Authorization": f"Bearer {token}"}
    try:
        resp = requests.post(f"{BASE_API}/tintas/", json=tinta, headers=headers, timeout=5)
        resp.raise_for_status()
        st.success("Tinta criada com sucesso!")
        return True
    except requests.HTTPError:
        st.error("Erro ao criar tinta")
    except Timeout:
        st.error("Tempo de conexão esgotado")
    except RequestException as e:
        st.error(f"Erro de conexão: {e}")
    return False

# --- Menu lateral ---
menu_options = ["Login", "Cadastro", "Chat", "Tintas"]
menu = st.sidebar.selectbox("Menu", menu_options, index=menu_options.index(st.session_state["menu"]))
st.session_state["menu"] = menu
access_token = st.session_state.get("access_token", None)

# --- Cadastro ---
if menu == "Cadastro":
    st.header("Criar Usuário")
    username = st.text_input("Username")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    if st.button("Criar", disabled=st.session_state["loading"]):
        if username and email and password:
            st.session_state["loading"] = True
            if criar_usuario(username, email, password):
                st.success("Usuário criado com sucesso!")
            st.session_state["loading"] = False
        else:
            st.warning("Todos os campos são obrigatórios")

# --- Login ---
elif menu == "Login":
    st.header("Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    if st.button("Entrar", disabled=st.session_state["loading"]):
        st.session_state["loading"] = True
        token = login(username, password)
        if token:
            st.session_state["access_token"] = token
            st.success("Login realizado com sucesso!")
            st.session_state["menu"] = "Tintas"
        st.session_state["loading"] = False

# --- Chat ---
elif menu == "Chat":
    st.header("Chat")
    question = st.text_input("Pergunta")
    if st.button("Enviar", disabled=st.session_state["loading"]):
        if question:
            st.session_state["loading"] = True
            result = enviar_chat(st.session_state["session_id"], question)
            if result:
                st.session_state["chat_history"].append({
                    "user": question,
                    "bot": {
                        "answer": result.get("answer", ""),
                        "image": result.get("image")
                    }
                })
            st.session_state["loading"] = False
        else:
            st.warning("Digite uma pergunta")


    # Exibir histórico do chat
    for msg in st.session_state["chat_history"]:
        st.markdown(f"**Você:** {msg['user']}")
        st.markdown(f"**Bot:** {msg['bot']['answer'] if isinstance(msg['bot'], dict) else msg['bot']}")
        # Exibe imagem se existir
        bot_image = msg['bot'].get("image") if isinstance(msg['bot'], dict) else None
        if bot_image and bot_image.lower() != "null":
            st.image(bot_image, caption="Imagem do bot", use_container_width=True)
        st.markdown("---")


# --- Tintas ---
elif menu == "Tintas":
    if not access_token:
        st.warning("Faça login para acessar as tintas")
    else:
        st.header("Tintas")
        st.subheader("Criar nova tinta")
        with st.form("form_criar_tinta"):
            nome = st.text_input("Nome")
            cor = st.text_input("Cor")
            tipo_parede = st.text_input("Tipo de Parede")
            ambiente = st.selectbox("Ambiente", ["Interno", "Externo", "Interno/Externo"])
            acabamento = st.text_input("Acabamento")
            features = st.text_input("Features")
            linha = st.text_input("Linha")
            submitted = st.form_submit_button("Criar Tinta")
            if submitted:
                if all([nome, cor, tipo_parede, ambiente, acabamento, features, linha]):
                    st.session_state["loading"] = True
                    criar_tinta(access_token, {
                        "nome": nome,
                        "cor": cor,
                        "tipo_parede": tipo_parede,
                        "ambiente": ambiente,
                        "acabamento": acabamento,
                        "features": features,
                        "linha": linha
                    })
                    st.session_state["loading"] = False
                else:
                    st.warning("Preencha todos os campos")

        st.subheader("Lista de tintas")
        tintas = listar_tintas(access_token)
        if tintas:
            st.dataframe(tintas)
