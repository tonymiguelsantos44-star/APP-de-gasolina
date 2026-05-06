import streamlit as st
st.title('Calculadora de Combustivel ⛽')
st.subheader('Escolha entre a Gasolina ou Etanol')
Gasolina = st.number_input('Digite o valor da Gasolina' ,min_value = 0.0)
Etanol = st.number_input('Digite o valor do Etanol' ,min_value = 0.0)

if Gasolina >0:
    Resultado = Etanol/Gasolina
    if Resultado <0.7:
        msg = 'Abasteça com Etanol🍃'
    else:
        msg = 'Abasteça com Gasolina ⛽'
else:
    st.warning('Os valores não podem ser 0 ')
if st.button('Calcular '):
    st.info(msg)  
    st.balloons()