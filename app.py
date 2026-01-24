import streamlit as st
import time
import random

# Configuración de página
st.set_page_config(page_title="Test de Memoria de Psicología", page_icon="🧠", layout="wide")

# Estilos CSS para que las palabras parezcan tarjetas
st.markdown("""
    <style>
    .word-card {
        background-color: #f0f2f6;
        border-radius: 10px;
        padding: 15px;
        text-align: center;
        font-weight: bold;
        font-size: 1.2rem;
        border: 2px solid #dfe1e5;
        margin: 5px;
    }
    </style>
    """, unsafe_allow_html=True)

# Listas de palabras (Se mantienen tus 30 palabras totales)
if 'listas' not in st.session_state:
    st.session_state.listas = [
        ["cartón", "Gato", "ladrón", "cauto", "Caballo", "supuesto", "payaso", "sarampión", "memoria", "sándalo"],
        ["lustroso", "Azul", "vector", "caudal", "santuario", "corteza prefrontal", "Santo Domingo", "sueldo", "Susana", "santo"],
        ["Tania", "camaleón", "caracol", "amnesia", "sustrato", "pie de atleta", "Configuración", "carta", "tuétano", "cantaor"]
    ]
    st.session_state.distractores = ["Coche", "veneno", "hipocampo", "codo de tenista", "Brasil", "suerte", "cuaderno", "castor", "zángano", "clavar"]
    
    # Preparar fase de test
    correctas = [p.lower() for lista in st.session_state.listas for p in lista]
    todas = [p for lista in st.session_state.listas for p in lista] + st.session_state.distractores
    random.shuffle(todas)
    st.session_state.todas_test = todas
    st.session_state.correctas_min = correctas

# Inicializar estados de la app
if 'paso' not in st.session_state:
    st.session_state.paso = 'inicio'
    st.session_state.lista_actual = 0
    st.session_state.aciertos = 0

# --- INTERFAZ VISUAL ---
st.title("🧠 Experimento de Memoria de Reconocimiento")

if st.session_state.paso == 'inicio':
    st.info("Esta actividad evalúa la memoria de trabajo y el efecto de interferencia.")
    st.write("Verás 3 tandas de palabras. Tienes 10 segundos por cada tanda para memorizarlas.")
    if st.button("EMPEZAR EXPERIMENTO", type="primary"):
        st.session_state.paso = 'memorizar'
        st.rerun()

elif st.session_state.paso == 'memorizar':
    i = st.session_state.lista_actual
    st.subheader(f"Tanda {i+1} de 3")
    
    # Renderizar palabras como tarjetas individuales en columnas
    palabras_actuales = st.session_state.listas[i]
    cols = st.columns(5) # 5 columnas para que se vea ordenado
    for idx, palabra in enumerate(palabras_actuales):
        with cols[idx % 5]:
            st.markdown(f'<div class="word-card">{palabra}</div>', unsafe_allow_html=True)
    
    st.write("") # Espacio
    progreso = st.progress(100)
    placeholder_tiempo = st.empty()
    
    for seg in range(10, -1, -1):
        progreso.progress(seg * 10)
        placeholder_tiempo.markdown(f"⏳ Tiempo restante: **{seg} segundos**")
        time.sleep(1)
    
    if st.session_state.lista_actual < 2:
        st.session_state.lista_actual += 1
        st.rerun()
    else:
        st.session_state.paso = 'test_instrucciones'
        st.rerun()

elif st.session_state.paso == 'test_instrucciones':
    st.success("¡Fase de memorización terminada!")
    st.write("A continuación, aparecerán palabras individuales. Indica si estaban en las tandas anteriores o si son nuevas.")
    if st.button("COMENZAR TEST"):
        st.session_state.paso = 'test_ejecucion'
        st.session_state.indice_test = 0
        st.rerun()

elif st.session_state.paso == 'test_ejecucion':
    idx = st.session_state.indice_test
    palabra = st.session_state.todas_test[idx]
    
    st.write(f"Palabra {idx + 1} de {len(st.session_state.todas_test)}")
    st.markdown(f"<div style='text-align: center; border: 3px solid #FF4B4B; padding: 20px; border-radius: 15px; margin-bottom: 20px;'><h1>{palabra.upper()}</h1></div>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("✅ SÍ, ESTABA", use_container_width=True):
            if palabra.lower() in st.session_state.correctas_min:
                st.session_state.aciertos += 1
            st.session_state.indice_test += 1
            if st.session_state.indice_test >= len(st.session_state.todas_test):
                st.session_state.paso = 'resultados'
            st.rerun()
    with col2:
        if st.button("❌ NO ESTABA", use_container_width=True):
            if palabra.lower() not in st.session_state.correctas_min:
                st.session_state.aciertos += 1
            st.session_state.indice_test += 1
            if st.session_state.indice_test >= len(st.session_state.todas_test):
                st.session_state.paso = 'resultados'
            st.rerun()

elif st.session_state.paso == 'resultados':
    st.balloons()
    st.header("📊 Tus Resultados")
    total = len(st.session_state.todas_test)
    porcentaje = (st.session_state.aciertos / total) * 100
    
    # Lógica de mensajes de diagnóstico
    if porcentaje >= 90:
        st.success(f"🏆 ¡Puntuación: {porcentaje:.1f}%! Eres lo más. Tienes una memoria fotográfica digna de estudio.")
    elif porcentaje >= 70:
        st.info(f"👍 ¡Puntuación: {porcentaje:.1f}%! Vas muy bien, aunque has tenido algún pequeño desliz. ¡Casi perfecto!")
    elif porcentaje >= 50:
        st.warning(f"⚖️ ¡Puntuación: {porcentaje:.1f}%! No está mal, pero necesitas mejorar tu concentración o tus reglas mnemotécnicas.")
    else:
        st.error(f"🚑 ¡Puntuación: {porcentaje:.1f}%! Deberías pedir cita con el médico... o dormir un poco más. La interferencia te ha ganado la partida.")

    st.metric("Aciertos Totales", f"{st.session_state.aciertos} de {total}")
    
    with st.expander("Explicación teórica para la profesora"):
        st.markdown("""
        Este experimento analiza la **memoria de reconocimiento**. Al presentar las palabras en tandas, se facilita la formación de 'chunks' o agrupaciones. 
        Sin embargo, la inclusión de distractores con alta carga semántica (como 'hipocampo' o 'cuaderno') pone a prueba la precisión de la huella de memoria, 
        evaluando si el sujeto realmente reconoce el estímulo o simplemente responde por familiaridad.
        """)
        
    if st.button("Intentar de nuevo"):
        st.session_state.clear()
        st.rerun()
