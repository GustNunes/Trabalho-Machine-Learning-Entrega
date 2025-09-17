import streamlit as st
import pandas as pd
from pycaret.regression import load_model, predict_model

# Carregar modelo treinado
model = load_model('modelo_et_final')

st.title("📱 Previsão de Faixa de Preço de Smartphones")

st.write("Preencha as informações do smartphone abaixo para prever a **faixa de preço em reais (R$)**.")

# Criar inputs
battery_power = st.number_input("Capacidade da bateria (mAh)", min_value=500, max_value=3000, value=1000)
blue = st.selectbox("Possui Bluetooth?", [0, 1])
clock_speed = st.number_input("Velocidade do clock (GHz)", min_value=0.5, max_value=3.0, value=1.0)
dual_sim = st.selectbox("Possui Dual SIM?", [0, 1])
fc = st.number_input("Câmera frontal (MP)", min_value=0, max_value=20, value=5)
four_g = st.selectbox("Suporta 4G?", [0, 1])
int_memory = st.number_input("Memória interna (GB)", min_value=2, max_value=512, value=32)
m_dep = st.number_input("Profundidade do celular (cm)", min_value=0.1, max_value=1.0, value=0.5)
mobile_wt = st.number_input("Peso do celular (g)", min_value=80, max_value=300, value=150)
n_cores = st.number_input("Número de núcleos do processador", min_value=1, max_value=12, value=4)
pc = st.number_input("Câmera principal (MP)", min_value=0, max_value=20, value=8)
px_height = st.number_input("Altura da resolução (px)", min_value=0, max_value=2000, value=800)
px_width = st.number_input("Largura da resolução (px)", min_value=0, max_value=2000, value=1200)
ram = st.number_input("RAM (MB)", min_value=256, max_value=8000, value=2048)
sc_h = st.number_input("Altura da tela (cm)", min_value=5, max_value=20, value=10)
sc_w = st.number_input("Largura da tela (cm)", min_value=2, max_value=15, value=7)
talk_time = st.number_input("Tempo de conversação (h)", min_value=2, max_value=30, value=12)
three_g = st.selectbox("Suporta 3G?", [0, 1])
touch_screen = st.selectbox("Tela sensível ao toque?", [0, 1])
wifi = st.selectbox("Possui Wi-Fi?", [0, 1])

# Criar DataFrame com os inputs
input_data = pd.DataFrame([[
    battery_power, blue, clock_speed, dual_sim, fc, four_g, int_memory,
    m_dep, mobile_wt, n_cores, pc, px_height, px_width, ram, sc_h, sc_w,
    talk_time, three_g, touch_screen, wifi
]], columns=[
    'battery_power', 'blue', 'clock_speed', 'dual_sim', 'fc', 'four_g',
    'int_memory', 'm_dep', 'mobile_wt', 'n_cores', 'pc', 'px_height',
    'px_width', 'ram', 'sc_h', 'sc_w', 'talk_time', 'three_g',
    'touch_screen', 'wifi'
])

# Dicionário de mapeamento (ajuste os valores conforme sua base)
faixa_preco = {
    0: "R$ 500 - R$ 1000",
    1: "R$ 1001 - R$ 2000",
    2: "R$ 2001 - R$ 3000",
    3: "Acima de R$ 3000"
}

if st.button("🔮 Prever Faixa de Preço"):
    prediction = predict_model(model, data=input_data)
    classe = prediction['prediction_label'][0]

    if classe in faixa_preco:
        st.success(f"A faixa de preço prevista é: **{faixa_preco[classe]}**")
    else:
        st.error("Não foi possível determinar a faixa de preço.")
