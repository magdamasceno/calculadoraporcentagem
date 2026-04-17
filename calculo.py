import streamlit as st

st.set_page_config(initial_sidebar_state="collapsed") # Esconde a barra lateral se houver
st.stop() # Interrompe tudo, deixando a tela vazia
import streamlit as st
 
st.title("Calculadora de Performance")
 
# Entradas de dados
total_geral = st.number_input("Total Geral de Reclamações", min_value=1)
resolvidas = st.number_input("Reclamações Resolvidas", min_value=0)
voltar_negocio = st.number_input("Voltariam a fazer negócio", min_value=0)
 
if st.button("Calcular Porcentagens"):
    # Cálculos
    porcentagem_resolvida = (resolvidas / total_geral) * 100
    porcentagem_voltar = (voltar_negocio / total_geral) * 100
 
    # Exibição dos resultados
    st.write(f"### Resultados:")
    st.success(f"Taxa de Resolução: **{porcentagem_resolvida:.2f}%**")
    st.info(f"Taxa de Fidelidade: **{porcentagem_voltar:.2f}%**")
