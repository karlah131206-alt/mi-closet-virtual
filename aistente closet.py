import streamlit as st
import json
import os

# --- PERSISTENCIA DE DATOS ---
DB_FILE = "mi_estilo_data.json"

def cargar_datos():
    default_data = {
        "perfil": {
            "nombre": "", "genero": "Mujer", "edad": "18-24", "cuerpo": "Triángulo", 
            "copa": "B", "talla_ropa": "M", "talla_zapato": 24, "guardado": False,
            "ocupacion": "Estudio", "detalle_ocupacion": "Universidad"
        },
        "favoritos": [],
        "historial": [],
        "closet": [],
        "config": {"modo_oscuro": True}
    }
    
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r") as f:
            datos = json.load(f)
            # Parche de seguridad para llaves faltantes
            if "ocupacion" not in datos["perfil"]:
                datos["perfil"]["ocupacion"] = "Estudio"
            if "closet" not in datos:
                datos["closet"] = []
            return datos
    return default_data

def guardar_datos(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f)

if 'data' not in st.session_state:
    st.session_state.data = cargar_datos()

st.set_page_config(page_title="Style Assistant", layout="wide")

# --- NAVEGACIÓN ---
with st.sidebar:
    st.title("👗 Menú")
    seccion = st.radio("Ir a:", ["🏠 Inicio", "👤 Mi Perfil", "🧥 Mi Closet", "⭐ Favoritos", "📜 Historial", "⚙️ Ajustes"])

# --- LÓGICA DE SECCIONES ---

if seccion == "🏠 Inicio":
    nombre = st.session_state.data['perfil']['nombre'] if st.session_state.data['perfil']['nombre'] else "Biker"
    st.header(f"✨ ¡Hola, {nombre}!")
    st.subheader("¿Qué vamos a utilizar hoy?")
    
    opciones_hoy = ["Casual", "Fiestas", "Cita", "Evento Especial"]
    ocupacion = st.session_state.data["perfil"]["ocupacion"]
    detalle = st.session_state.data["perfil"]["detalle_ocupacion"]
    
    if ocupacion == "Estudio":
        opciones_hoy.insert(0, f"Escuela ({detalle})")
    elif ocupacion == "Trabajo":
        opciones_hoy.insert(0, f"Trabajo ({detalle})")
        
    eleccion = st.selectbox("Selecciona la ocasión:", opciones_hoy)
    st.divider()
    st.write(f"💡 Propuesta para **{eleccion}**: Un outfit con vibra **Grunge** que resalte tu estilo.")

elif seccion == "👤 Mi Perfil":
    st.header("👤 Mi Información Personal")
    if st.session_state.data["perfil"]["guardado"]:
        st.markdown(f"""
        <div style="background-color: #1e1e1e; padding: 20px; border-radius: 15px; border: 1px solid #333; margin-bottom: 20px;">
            <h2 style="margin: 0;">{st.session_state.data['perfil']['nombre']} ♀️</h2>
            <p style="color: #888;">Información de tallas: <b>Yo</b></p>
            <hr style="border: 0.5px solid #444;">
            <p>📏 <b>Cuerpo:</b> {st.session_state.data['perfil']['cuerpo']} | 👚 <b>Talla:</b> {st.session_state.data['perfil']['talla_ropa']}</p>
            <p>💼 <b>Actividad:</b> {st.session_state.data['perfil']['ocupacion']} ({st.session_state.data['perfil']['detalle_ocupacion']})</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("✏️ Editar mi información"):
            st.session_state.data["perfil"]["guardado"] = False
            st.rerun()
    else:
        # Formulario (Igual al anterior)
        col1, col2 = st.columns(2)
        with col1:
            st.session_state.data["perfil"]["nombre"] = st.text_input("Nombre", st.session_state.data["perfil"]["nombre"])
            st.session_state.data["perfil"]["ocupacion"] = st.selectbox("¿A qué te dedicas?", ["Estudio", "Trabajo", "Ambos", "Hogar"])
            if "Estudio" in st.session_state.data["perfil"]["ocupacion"]:
                st.session_state.data["perfil"]["detalle_ocupacion"] = st.selectbox("Nivel educativo", ["Secundaria", "Prepa", "Universidad"])
            else:
                st.session_state.data["perfil"]["detalle_ocupacion"] = st.text_input("Detalle", "Oficina")
        with col2:
            st.session_state.data["perfil"]["talla_ropa"] = st.selectbox("Talla", ["S", "M", "L"], index=1)
            st.session_state.data["perfil"]["cuerpo"] = st.selectbox("Cuerpo", ["Triángulo", "Pera", "Atlético"])
        
        if st.button("💾 Guardar"):
            st.session_state.data["perfil"]["guardado"] = True
            guardar_datos(st.session_state.data)
            st.rerun()

elif seccion == "🧥 Mi Closet":
    st.header("🧥 Mi Closet Digital")
    st.write("Sube tus prendas para organizar tus outfits.")
    img = st.file_uploader("Subir foto de prenda", type=["jpg", "png"])
    if img:
        st.image(img, width=200)
        st.success("Prenda visualizada.")

elif seccion == "⭐ Favoritos":
    st.header("⭐ Mis Outfits Favoritos")
    st.info("Aquí aparecerán los looks que guardes con una estrella.")

elif seccion == "📜 Historial":
    st.header("📜 Historial")
    if not st.session_state.data["historial"]:
        st.info("No hay historial aún.")
    else:
        for h in st.session_state.data["historial"]:
            st.write(f"· {h}")

elif seccion == "⚙️ Ajustes":
    st.header("⚙️ Ajustes")
    
    # --- BLOQUE DE APARIENCIA ---
    st.markdown("### Apariencia")
    # Este es el interruptor que viste en la imagen WhatsApp Image 2026-05-03 at 22.07.17.jpeg
    modo_oscuro = st.toggle("🌙 Modo Oscuro", value=st.session_state.data.get("config", {}).get("modo_oscuro", True))
    
    # Guardamos la preferencia en el archivo JSON
    if "config" not in st.session_state.data:
        st.session_state.data["config"] = {}
    st.session_state.data["config"]["modo_oscuro"] = modo_oscuro
    guardar_datos(st.session_state.data)
    
    st.divider()

    # --- BLOQUE DE CUENTA (Basado en tu imagen WhatsApp Image 2026-05-03 at 22.07.20.jpeg) ---
    st.markdown("### Cuenta")
    col_izq, col_der = st.columns([1, 1])
    
    with col_izq:
        st.write("Limpiar caché")
        st.write("Ruta de descargas")
        
    with col_der:
        st.write("0.0B")
        # El texto gris pequeño que aparece en tu captura
        st.caption("/storage/emulated/0/Android/data/com.style.app/files") 

    st.divider()
    st.caption("Versión 1.0.2 - Style Assistant")