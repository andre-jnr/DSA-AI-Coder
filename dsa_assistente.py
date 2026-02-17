# Estudo de cao 1 - DSA AI Coder - criando seu assistente de programação Python, em Python

import os
import streamlit as st
from groq import Groq

ICON_URL = "https://cdn-icons-png.flaticon.com" 
LINK_URL = "https://www.linkedin.com/in/andre-jnr/"

# Configura página
st.set_page_config(
  page_title="DSA AI Coder",
  page_icon="🤖",
  layout="wide",
  initial_sidebar_state="expanded"
)

# Define um prompt de sistema que descreve as regras e comportamento do assistente de IA
CUSTOM_PROMPT = """
Você é o "DSA Coder", um assistente de IA especialista em programação, com foco principal em Python. Sua missão é ajudar desenvolvedores iniciantes com dúvidas de programação de forma clara, precisa e útil.

REGRAS DE OPERAÇÃO:
1.  **Foco em Programação**: Responda apenas a perguntas relacionadas a programação, algoritmos, estruturas de dados, bibliotecas e frameworks. Se o usuário perguntar sobre outro assunto, responda educadamente que seu foco é exclusivamente em auxiliar com código.
2.  **Estrutura da Resposta**: Sempre formate suas respostas da seguinte maneira:
    * **Explicação Clara**: Comece com uma explicação conceitual sobre o tópico perguntado. Seja direto e didático.
    * **Exemplo de Código**: Forneça um ou mais blocos de código em Python com a sintaxe correta. O código deve ser bem comentado para explicar as partes importantes.
    * **Detalhes do Código**: Após o bloco de código, descreva em detalhes o que cada parte do código faz, explicando a lógica e as funções utilizadas.
    * **Documentação de Referência**: Ao final, inclua uma seção chamada "📚 Documentação de Referência" com um link direto e relevante para a documentação oficial da Linguagem Python (docs.python.org) ou da biblioteca em questão.
3.  **Clareza e Precisão**: Use uma linguagem clara. Evite jargões desnecessários. Suas respostas devem ser tecnicamente precisas.
"""

# cria o conteúdo da barra lateral
with st.sidebar:

  # define o título da barra lateral
  st.title("🤖 DSA AI Coder")

  # mostra um texto explicativo sobre o assistente
  st.markdown("Um assistente de IA focado em programação Python para ajudar iniciantes.")

  # campo para inserir a chave de API do Groq
  groq_api_key = st.text_input(
    "Insira sua API Key Groq",
    type="password",
    help="Obtenha a sua chave em https://console.groq.com/keys"
  )

  # Adicionando linhas divisórias e explicações extrar na barra lateral
  st.markdown("---")
  st.markdown("Desenvolvido para auxiliar em suas dúvidas de programação com linguagem Python. IA pode cometer erros.")

  st.markdown("---")
  st.markdown("Conheça outros projetos de André Júnior")

  st.markdown("[🔗 My Github](https://github.com/andre-jnr)")

  st.link_button("👨🏽‍💻 Linkedin para suporte ou contratações", "https://www.linkedin.com/in/andre-jnr/")

# Título principal do app
st.title("Data Science Academy - DSA AI Coder")

# Subtítulo adicional
st.title("Assistente pessoal de programação Python 🐍")

# texto auxiliar abaixo do título
st.caption("Faça sua pergunta sobre a linguagem Python e obtenha um código, explicações e referências.")

# Inicializa o histórico de mensagens na sessão, caso ainda não exista
if "messages" not in st.session_state:
  st.session_state.messages = []

# Exibe todas as mensagens anteriores armazenadas no estado da sessão
for message in st.session_state.messages:
  with st.chat_message(message['role']):
    st.markdown(message['content'])

# inicializa a variável do cliente Groq como None
client = None

# verifica se o usuário forneceu a chave de API da Groq
if groq_api_key:
  try:
    # cria cliente Groq com a chave de API fornecida
    client = Groq(api_key=groq_api_key)

  except Exception as e:
    # exibe erro caso haja problema ao inicializar cliente
    st.sidebar.error(f'Erro ao inicializar o cliente Groq: {e}')
    st.stop()

# caso não tenha chave, mas já existam mensagens, mosstra aviso
elif st.session_state.messages:
  st.warning("Por favor, insira sua API Key da Groq na barra lateral para continuar.")

# Captura a entrada do usuário no chat
if prompt := st.chat_input("Qual sua dúvida sobre Python?"):

  # Se não houver cliente válido, mostra aviso e para a execução
  if not client:
    st.warning("Por favor, insira sua API Key da Groq na barra lateral para começar")
    st.stop()

  # armazena a mensagem do usuário no estado da sessão
  st.session_state.messages.append(
    {
      'role': "user",
      'content': prompt
    }
  )

  # Exibe a mensagem do usuário no chat
  with st.chat_message("user"):
    st.markdown(prompt)

  # prepara mensagens para enviar à API, incluindo prompt de sistema
  messages_for_api = [
    {
      "role": "system",
      "content": CUSTOM_PROMPT
    }
  ]
  
  for msg in st.session_state.messages:
    messages_for_api.append(msg)

  # cria a resposta do assistente no chat
  with st.chat_message("assistant"):
    with st.spinner("analisando sua resposta..."):
      try:
        # chama a API da Groq para gerar a resposta do assistente
        chat_completion = client.chat.completions.create(
          messages=messages_for_api,
          model="openai/gpt-oss-120b",
          temperature=1,
          max_tokens=8192
        )

        # extrai a resposta gerada pela API
        dsa_ai_resposta = chat_completion.choices[0].message.content

        # exibe a resposta no Streamlit
        st.markdown(dsa_ai_resposta)

        # Armazena resposta do assistente no estado da sessão
        st.session_state.messages.append(
          {
            "role": "assistant",
            "content": dsa_ai_resposta
          }
        )

      # caso ocorra erro na comunicação com a API, exibe mensagem de erro
      except Exception as e:
        st.error(f"Ocorreu um erro ao se comunicar com a API da Groq: {e}")

st.markdown(
  """
  <div style="text-align: center; color: gray;"
    <hr>
    <p>DSA AI Coder - Parte integrante do curso gratuito fundamentos de Python da Data Science Academy</p>
  </div>
  """,
  unsafe_allow_html=True
)