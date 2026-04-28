import streamlit as st
import datetime

# Configuración de la página
st.set_page_config(page_title="Nuestro Check-in", page_icon="❤️")

st.title("Hola Linda ❤️")
st.subheader("¿Cómo te sientes en este momento?")

# Diccionario de mensajes según el ánimo
respuestas = {
    "Feliz": "¡Me encanta saber eso! Tu sonrisa es mi parte favorita del día. 🥰",
    "Cansada": "Has trabajado duro. Te mereces un descanso gigante. ¿Qué tal un masajito cuando nos veamos? 💆‍♀️",
    "Triste": "Lo siento mucho, amor. Recuerda que estoy aquí para escucharte siempre. Te envío un abrazo virtual apretado. 🫂",
    "Estresada": "Respira profundo. Eres capaz de todo, pero no tienes que hacerlo todo hoy. Vamos paso a paso. ✨",
    "Te extraño": "¡Yo también te extraño muchísimo! Ya falta menos para vernos. Cuento los minutos. ⏳❤️"
}

# Interfaz de usuario
opcion = st.selectbox("Selecciona tu estado de ánimo:", list(respuestas.keys()))

if st.button("Enviar Check-in"):
    st.balloons() # Animación de celebración
    mensaje = respuestas[opcion]
    
    st.markdown(f"### {mensaje}")
    
    # Registro de la fecha
    ahora = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")
    st.caption(f"Check-in realizado el: {ahora}")

# Sección de Cupón Especial
st.divider()
st.write("### 🎁 Regalo del día")
if st.button("Generar Cupón"):
    cupones = [
        "Válido por: Una cena elegida por ti 🍕",
        "Válido por: Una tarde de pelis sin interrupciones 🎬",
        "Válido por: Un helado en nuestra plaza favorita 🍦",
        "Válido por: Un beso gigante al vernos 💋"
    ]
    import random
    st.success(random.choice(cupones))