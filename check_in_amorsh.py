import streamlit as st
import datetime

# Configuración de la página
st.set_page_config(page_title="Nuestro Check-in", page_icon="❤️")

st.title("Hola Linda ❤️")
st.subheader("¿Cómo te sientes en este momento?")

# Diccionario de mensajes según el ánimo
respuestas = {
    "Feliz": "Me encanta saber eso amorchito, tu hermosa sonrisa es mi parte favorita de todo el dia",
    "Cansada": "Has trabajado muchisimo, te mereces un descanso gigante y flojear lo que qieras. ¿Qué tal un masajito cuando nos veamos?",
    "Triste": "Lo siento mucho amorchito. Pero recuerda que estoy aquí para escucharte siempre y jamas dejarte solita, te envío un abrazo virtual apretado y rico",
    "Estresada": "Respira profundo, inhala y exalha. Tu rres capaz de todo, pero no tienes que hacerlo de un viaje princesa, vaya pasito a pasito. ✨",
    "Te extraño": "Yo también te extraño muchísimo, pero ya falta menos para vernos, estoy contando los minutos y segundos ⏳❤️"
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
        "Válido por: Un beso en donde quieras",
        "Válido por: Una noche de pelis sin preocupaciones",
        "Válido por: Comprarte el helado que quieras 🍦",
        "Válido por: Un abrazo gigante al vernos 💋"
    ]
    import random
    st.success(random.choice(cupones))
