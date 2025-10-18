import streamlit as st
from transformers import pipeline

# Carregar modelo de sumarização
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

# Título do app
st.title("📝 Gerador de Resumos com Inteligência Artificial")
st.write("Cole um texto longo abaixo e veja um resumo automático.")

# Área de texto
input_text = st.text_area("Digite ou cole o texto aqui:", height=250)

# Botão para gerar resumo
if st.button("Gerar Resumo"):
    if len(input_text.strip()) > 0:
        with st.spinner("Gerando resumo..."):
            summary = summarizer(
                input_text,
                max_length=130,
                min_length=30,
                do_sample=False
            )[0]['summary_text']
            st.subheader("Resumo gerado:")
            st.success(summary)
    else:
        st.warning("Por favor, insira um texto para resumir.")
