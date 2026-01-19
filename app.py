import streamlit as st
import time
import random

# Configuración de página
st.set_page_config(page_title="Test de Memoria de Psicología", page_icon="🧠")

# Listas de palabras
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
    st.session_state.respuestas = {}
    st.session_state.aciertos = 0

# --- INTERFAZ VISUAL ---
st.title("🧠 Experimento de Memoria de Reconocimiento")

if st.session_state.paso == 'inicio':
    st.info("Esta actividad evalúa la memoria de trabajo y el efecto de interferencia.")
    st.write("Verás 3 listas de palabras. Tienes 10 segundos por cada una.")
    if st.button("EMPEZAR EXPERIMENTO", type="primary"):
        st.session_state.paso = 'memorizar'
        st.rerun()

elif st.session_state.paso == 'memorizar':
    i = st.session_state.lista_actual
    st.subheader(f"Lista {i+1} de 3")
    
    # Contenedor visual para las palabras
    palabras_texto = "  •  ".join(st.session_state.listas[i])
    st.markdown(f"### {palabras_texto}")
    
    progreso = st.progress(100)
    for seg in range(10, -1, -1):
        progreso.progress(seg * 10)
        time.sleep(1)
    
    if st.session_state.lista_actual < 2:
        st.session_state.lista_actual += 1
        st.rerun()
    else:
        st.session_state.paso = 'test_instrucciones'
        st.rerun()

elif st.session_state.paso == 'test_instrucciones':
    st.success("¡Fase de memorización terminada!")
    st.write("A continuación, se te presentarán palabras una a una. Deberás indicar si estaban en alguna de las listas anteriores.")
    if st.button("COMENZAR TEST"):
        st.session_state.paso = 'test_ejecucion'
        st.session_state.indice_test = 0
        st.rerun()

elif st.session_state.paso == 'test_ejecucion':
    idx = st.session_state.indice_test
    palabra = st.session_state.todas_test[idx]
    
    st.write(f"Palabra {idx + 1} de {len(st.session_state.todas_test)}")
    st.markdown(f"## ¿Estaba esta palabra? : **{palabra.upper()}**")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("SÍ, ESTABA", use_container_width=True):
            if palabra.lower() in st.session_state.correctas_min:
                st.session_state.aciertos += 1
            st.session_state.indice_test += 1
            if st.session_state.indice_test >= len(st.session_state.todas_test):
                st.session_state.paso = 'resultados'
            st.rerun()
    with col2:
        if st.button("NO ESTABA", use_container_width=True):
            if palabra.lower() not in st.session_state.correctas_min:
                st.session_state.aciertos += 1
            st.session_state.indice_test += 1
            if st.session_state.indice_test >= len(st.session_state.todas_test):
                st.session_state.paso = 'resultados'
            st.rerun()

elif st.session_state.paso == 'resultados':
    st.balloons()
    st.header("📊 Resultados del Test")
    total = len(st.session_state.todas_test)
    porcentaje = (st.session_state.aciertos / total) * 100
    
    st.metric("Puntuación Final", f"{st.session_state.aciertos} / {total}", f"{porcentaje:.1f}%")
    
    st.markdown("""
    ### Justificación Psicopedagógica
    Este experimento analiza la **memoria de reconocimiento**. El uso de distractores de la misma categoría semántica 
    evalúa la precisión del recuerdo y la posible creación de falsos recuerdos por **interferencia**.
    """)
    if st.button("Reiniciar"):
        st.session_state.clear()
        st.rerun()
