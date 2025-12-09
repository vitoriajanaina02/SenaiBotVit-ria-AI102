import streamlit as st
import ChatBot as bot

st.set_page_config(page_title="VihBot", page_icon="🦮", layout="centered")

# Configuração inicial da página
st.title("🦮 VihBot")


st.caption("Implementação do projeto integrador entre tecnologias de I.A Generativa e Síntase de voz da Microsoft")

# Inicialização da memória (cache)
if "messages" not in st.session_state:
    st.session_state.messages = [
        {'role': 'system', 'content': "Você é um professor assistente prestativo e conciso"}
    ]

# RENDERIZAR AS MENSAGENS ANTIGAS
for msg in st.session_state.messages:
    if msg['role'] != "system":
        with st.chat_message(msg["role"]):
            st.markdown(msg['content'])


# ÁREA DE INTERAÇÃO
prompt = st.chat_input("Digite qualquer dúvida para a VihBot...")

if prompt:
    # 1. Exibir e guardar a mensagem do usuário
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({'role': 'user', 'content': prompt})

    # 2. Gerar a resposta do chatgpt
    with st.chat_message("assistant"):
        with st.spinner("Consultado o cérebro da IA..."):

    # Processamento da função de resposta da i.a
            resposta_ChatBot = bot.obter_resposta_ia(st.session_state.messages)

            st.markdown(resposta_ChatBot)

            bot.falar_texto(resposta_ChatBot)

    st.session_state.messages.append({'role': 'assistent', 'content': resposta_ChatBot})

with st.sidebar:
    # BOTÃO PARA RECONHECER A FALA DO MICROFONE
    if st.button("🎤 Falar pelo microfone"):

        aviso = st.info("Estou ouvindo... Fale algo")

        texto_ouvido, resposta_ia = bot.conversar_por_voz(st.session_state.messages)

        aviso.empty()

        # Validação para verificar se reconheceu a fala
        if texto_ouvido:
            st.success(f"O texto foi reconhecido: {texto_ouvido}")

        # Adicionar a mensagem do usuário no chat
            st.session_state.messages.append({'role': 'user', 'content': texto_ouvido})
            
        # Exibir a msg no chat
            with st.chat_message("user"):
                st.markdown(texto_ouvido)

            with st.chat_message("assistant"):
                st.markdown(resposta_ia)

            st.session_state.messages.append({'role': 'assistant', 'content': resposta_ia})

            st.rerun()

    


    if st.button("🧹 Limpar conversa"):
        st.session_state.messages = [
            {'role': 'system', 'content': "Você é um professor assistente prestativo e conciso."}
        ]
        st.rerun()

