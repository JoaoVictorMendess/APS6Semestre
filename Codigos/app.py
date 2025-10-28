import streamlit as st
import sqlite3
import cv2
import numpy as np
from utils import (
    carregar_imagem_sqlite,
    verificar_acesso,
    verificar_usuario,
    criar_usuario,
    analyze_face_components,
    verificar_acesso_biometrico
)

# --- Configurações ---
st.set_page_config(page_title="Sistema de Biometria Facial", page_icon="👤", layout="centered")
con = sqlite3.connect("C:/Users/joaov/APS6Semestre/Codigos/banco_biometria.sqlite")
cur = con.cursor()

# --- Session state ---
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'usuario' not in st.session_state:
    st.session_state.usuario = ""
if 'ready_to_capture_login' not in st.session_state:
    st.session_state.ready_to_capture_login = False
if 'ready_to_capture_cadastro' not in st.session_state:
    st.session_state.ready_to_capture_cadastro = False

orientacoes = """
### 🧾 ORIENTAÇÕES
1. Ambiente bem iluminado (sem luz direta no rosto).  
2. Sem óculos, bonés, toucas ou acessórios que cubram o rosto.  
3. Rosto centralizado e posição vertical.  
4. Evite inclinar a cabeça ou se afastar da câmera.  
5. Somente o seu rosto deve aparecer na imagem.

💡 Capture a foto usando o botão abaixo.
"""

# --- Layout principal ---
st.title("👤 Sistema de Login e Cadastro Facial")
menu = st.sidebar.selectbox("Menu", ["Login", "Cadastrar", "Sair"])

# ------------------- LOGIN -------------------
if menu == "Login":
    st.subheader("🔑 Login de Usuário")
    usuario = st.text_input("Usuário:")
    senha = st.text_input("Senha:", type="password")

    if st.button("Entrar"):
        if not verificar_usuario(usuario, cur):
            st.error("Usuário não encontrado!")
        elif not verificar_acesso(usuario, senha, cur):
            st.error("Senha incorreta!")
        else:
            st.success(f"✅ Usuário {usuario} autenticado!")
            st.session_state.logged_in = True
            st.session_state.usuario = usuario
            st.session_state.ready_to_capture_login = True

    # Botão de captura aparece após login
    if st.session_state.logged_in and st.session_state.ready_to_capture_login:
        st.info(orientacoes)
        st.subheader("📸 Capture seu rosto para verificação")
        foto = st.camera_input("Tire uma foto")

        if foto is not None and st.button("Verificar acesso"):
            bytes_img = foto.getvalue()
            np_arr = np.frombuffer(bytes_img, np.uint8)
            imagem = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

            valid_face, msg_face = analyze_face_components(imagem)
            if not valid_face:
                st.error(msg_face)
            else:
                st.success(msg_face)
                try:
                    imagem_banco = carregar_imagem_sqlite(st.session_state.usuario, cur)
                    valid_bio, msg_bio = verificar_acesso_biometrico(imagem, imagem_banco)
                    if valid_bio:
                        st.success(msg_bio)
                    else:
                        st.error(msg_bio)
                except Exception as e:
                    st.error(f"❌ Erro durante verificação biométrica: {str(e)}")
            # Reseta o botão
            st.session_state.ready_to_capture_login = False

# ------------------- CADASTRO -------------------
elif menu == "Cadastrar":
    st.subheader("🧍 Cadastro de Novo Usuário")
    usuario = st.text_input("Crie um nome de usuário:")
    senha = st.text_input("Crie uma senha:", type="password")

    if st.button("Cadastrar"):
        if verificar_usuario(usuario, cur):
            st.warning("⚠️ Nome de usuário indisponível.")
        else:
            st.success(f"✅ Usuário {usuario} disponível!")
            st.session_state.usuario = usuario
            st.session_state.ready_to_capture_cadastro = True
            st.info(orientacoes)

    if st.session_state.ready_to_capture_cadastro:
        st.subheader("📸 Capture seu rosto para cadastro")
        foto = st.camera_input("Tire uma foto")

        if foto is not None and st.button("Finalizar cadastro"):
            bytes_img = foto.getvalue()
            np_arr = np.frombuffer(bytes_img, np.uint8)
            imagem = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

            valid_face, msg_face = analyze_face_components(imagem)
            if not valid_face:
                st.error(msg_face)
            else:
                st.success(msg_face)
                criar_usuario(usuario, senha, imagem, cur)
                con.commit()
                st.success("✅ Usuário criado com sucesso!")
                st.session_state.ready_to_capture_cadastro = False

# ------------------- SAIR -------------------
elif menu == "Sair":
    st.write("👋 Você saiu do sistema.")
    st.session_state.logged_in = False
    st.session_state.usuario = ""
    st.session_state.ready_to_capture_login = False
    st.session_state.ready_to_capture_cadastro = False
    st.stop()

# --- Fechar conexão ---
con.close()
