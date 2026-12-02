import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image

st.set_page_config(page_title="CardioIA — Demo de visão computacional", page_icon="🫀")
st.title("🫀 CardioIA — Análise experimental de radiografia")
st.warning("Protótipo acadêmico. Não é diagnóstico, não substitui avaliação médica e não deve ser usado para decisões clínicas.")
st.write("Modelo binário experimental: NORMAL / PNEUMONIA. Carregue uma imagem para obter uma predição.")
model_path = st.sidebar.text_input("Arquivo do modelo Keras", "cardioia_cnn.keras")
uploaded = st.file_uploader("Envie radiografia de tórax (PNG/JPG)", type=["png", "jpg", "jpeg"])

@st.cache_resource
def load_model(path):
    return tf.keras.models.load_model(path)

if uploaded:
    image = Image.open(uploaded).convert("RGB").resize((224, 224))
    st.image(image, caption="Imagem redimensionada (224 × 224)", use_container_width=True)
    if st.button("Executar predição"):
        try:
            model = load_model(model_path)
            x = np.asarray(image, dtype=np.float32)[None, ...]
            prob = float(model.predict(x, verbose=0)[0][0])
            predicted = "PNEUMONIA (predição)" if prob >= 0.5 else "NORMAL (predição)"
            st.subheader(predicted)
            st.metric("Probabilidade estimada para PNEUMONIA", f"{prob:.1%}")
            st.caption("Probabilidade gerada pelo modelo, não representa risco clínico individual nem certeza diagnóstica.")
        except Exception as e:
            st.error(f"Não foi possível carregar o modelo ou processar a imagem: {e}")
