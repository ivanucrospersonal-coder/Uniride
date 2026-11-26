import random
import streamlit as st

st.set_page_config(
    page_title="UniRide · Prototipo Manipulable SIT (CUC)",
    page_icon="U",
    layout="centered",
)

VIAJES_BASE = [
    {
        "id": 1,
        "iniciales": "C",
        "iniciales_detalle": "CD",
        "conductor": "Carlos Delgado",
        "facultad": "Ingenieria",
        "genero": "Masculino",
        "origen": "Soledad",
        "ruta_corta": "Soledad → CUC Campus",
        "horario": "6:30 a. m.",
        "cupos": 2,
        "pasajeros_totales": 3,
        "aporte": 4000,
        "gasolina": 8000,
        "parqueadero": 4000,
        "rating": "4.9 ★",
        "placa": "KML-482",
        "velocidad": "38 km/h",
        "distancia": "1.2 km",
        "llegada": "6:55 a. m.",
    },
    {
        "id": 2,
        "iniciales": "M",
        "iniciales_detalle": "MF",
        "conductor": "María Fernanda Ruiz",
        "facultad": "Ingenieria",
        "genero": "Femenino",
        "origen": "Soledad",
        "ruta_corta": "Soledad → CUC Campus",
        "horario": "6:45 a. m.",
        "cupos": 1,
        "pasajeros_totales": 4,
        "aporte": 3500,
        "gasolina": 10000,
        "parqueadero": 4000,
        "rating": "5 ★",
        "placa": "JTR-915",
        "velocidad": "34 km/h",
        "distancia": "1.8 km",
        "llegada": "7:10 a. m.",
    },
    {
        "id": 3,
        "iniciales": "A",
        "iniciales_detalle": "AG",
        "conductor": "Andrea Gómez",
        "facultad": "Arquitectura",
        "genero": "Femenino",
        "origen": "Malambo",
        "ruta_corta": "Malambo → CUC Campus",
        "horario": "6:40 a. m.",
        "cupos": 3,
        "pasajeros_totales": 4,
        "aporte": 3750,
        "gasolina": 11000,
        "parqueadero": 4000,
        "rating": "4.8 ★",
        "placa": "PQN-304",
        "velocidad": "41 km/h",
        "distancia": "2.4 km",
        "llegada": "7:08 a. m.",
    },
]


def format_cop(valor: int) -> str:
    return f"${valor:,} COP".replace(",", ".")


def format_precio_corto(valor: int) -> str:
    return f"${valor:,}".replace(",", ".")


def init_state(full_reset: bool = False):
    defaults = {
        "paso": 1,
        "rol": "Pasajero",
        "correo": "estudiante@cuc.edu.co",
        "otp_enviado": False,
        "otp_codigo": "482910",
        "contacto_confianza": "Mamá (300 123 4567)",
        "modo_busqueda": "Buscar viaje",
        "origen_seleccionado": "Soledad (Calle 30 / Hipódromo)",
        "hora_salida": "6:30 a. m.",
        "jornada": "Nocturno",
        "solo_mujeres": False,
        "mi_facultad": False,
        "viaje_id": 1,
        "cupo_solicitado": False,
        "alerta_activa": None,
        "llegada_simulada": False,
        "calificacion": None,
        "mostrar_guion": False,
        "viaje_publicado": None,
    }
    for k, v in defaults.items():
        if full_reset or k not in st.session_state:
            st.session_state[k] = v


init_state(full_reset=False)


def ir_a_paso(n: int):
    st.session_state.paso = n


st.markdown(
    """
    <style>
        .stApp {
            background-color: #0d1320;
            color: #f8fafc;
        }
        .block-container {
            max-width: 680px !important;
            padding-top: 1.2rem !important;
            padding-bottom: 3rem !important;
        }
        .top-header {
            display: flex;
            align-items: center;
            gap: 12px;
            margin-bottom: 12px;
        }
        .logo-box {
            width: 38px;
            height: 38px;
            border-radius: 9px;
            background: #c8102e;
            color: #ffffff;
            font-weight: 800;
            font-size: 20px;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        .badge-pill {
            background: #5b1322;
            color: #ff9eb0;
            border: 1px solid #9e1b32;
            padding: 2px 9px;
            border-radius: 999px;
            font-size: 12px;
            font-weight: 600;
            margin-left: 8px;
        }
        .sub-header {
            color: #94a3b8;
            font-size: 13px;
            margin-top: 2px;
        }
        .preview-pill {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            background: #182235;
            color: #cbd5e1;
            border: 1px solid #28354e;
            border-radius: 999px;
            padding: 5px 14px;
            font-size: 12.5px;
            margin: 6px auto 12px auto;
        }
        .green-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #22c55e;
            display: inline-block;
        }
        .phone-shell {
            background: #111827;
            border: 6px solid #253047;
            border-radius: 36px;
            padding: 14px 12px 18px 12px;
            box-shadow: 0 24px 60px rgba(0,0,0,0.55);
        }
        .phone-notch-bar {
            display: flex;
            justify-content: space-between;
            align-items: center;
            color: #e2e8f0;
            font-size: 12px;
            font-weight: 600;
            padding: 2px 12px 10px 12px;
        }
        .notch-pill {
            width: 86px;
            height: 18px;
            background: #030712;
            border-radius: 999px;
        }
        .phone-screen {
            background: #f8fafc;
            color: #0f172a;
            border-radius: 24px;
            padding: 20px 18px;
        }
        .app-muted {
            color: #64748b;
            font-size: 12.5px;
        }
        .app-label {
            color: #1e293b;
            font-size: 13px;
            font-weight: 700;
            margin-bottom: 4px;
        }
        .app-card {
            background: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 14px;
            padding: 14px;
            margin-bottom: 12px;
        }
        .map-box {
            background: #172238;
            color: #f8fafc;
            border-radius: 14px;
            padding: 14px;
            margin: 10px 0 14px 0;
        }
        .route-dots {
            border-top: 3px dashed #38bdf8;
            margin: 18px 0;
            opacity: 0.85;
        }
        .dark-summary {
            background: #0f172a;
            color: #ffffff;
            border-radius: 12px;
            padding: 12px 14px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-top: 10px;
        }
        .avatar-circle {
            width: 34px;
            height: 34px;
            border-radius: 50%;
            background: #c8102e;
            color: #ffffff;
            font-weight: 700;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            font-size: 14px;
        }
        div.stButton > button[kind="primary"] {
            background-color: #c8102e !important;
            border-color: #c8102e !important;
            color: #ffffff !important;
            border-radius: 10px !important;
            font-weight: 700 !important;
        }
        div.stButton > button[kind="primary"]:hover {
            background-color: #a80c25 !important;
            border-color: #a80c25 !important;
        }
        div.stButton > button[kind="secondary"] {
            border-radius: 10px !important;
            font-weight: 600 !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="top-header">
        <div class="logo-box">U</div>
        <div>
            <div style="font-size: 18px; font-weight: 800; color: #f8fafc;">
                UniRide <span class="badge-pill">Prototipo Manipulable SIT</span>
            </div>
            <div class="sub-header">Laboratorio de Startup · Universidad de la Costa (CUC)</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

pasos_labels = {
    1: "1. Login OTP",
    2: "2. Buscar",
    3: "3. Viajes",
    4: "4. Aporte",
    5: "5. En Camino",
}

nav_cols = st.columns(5)
for idx, num in enumerate([1, 2, 3, 4, 5]):
    with nav_cols[idx]:
        es_activo = st.session_state.paso == num
        if st.button(
            pasos_labels[num],
            key=f"nav_step_{num}",
            type="primary" if es_activo else "secondary",
            use_container_width=True,
        ):
            ir_a_paso(num)
            st.rerun()

act_col1, act_col2, _ = st.columns([1.3, 1.1, 2.6])
with act_col1:
    if st.button("📖 Guion de Clase", key="btn_guion", use_container_width=True):
        st.session_state.mostrar_guion = not st.session_state.mostrar_guion
        st.rerun()
with act_col2:
    if st.button("↺ Reiniciar", key="btn_reiniciar", use_container_width=True):
        init_state(full_reset=True)
        st.rerun()

if st.session_state.mostrar_guion:
    with st.expander("Guion de Clase — Recorrido del Prototipo SIT (UniRide CUC)", expanded=True):
        st.markdown(
            """
            1. **Paso 1 (Login OTP):** Verifica acceso exclusivo con correo `@cuc.edu.co` y registra contacto familiar de confianza.
            2. **Paso 2 (Buscar):** Configura origen hacia la CUC, horario y filtros SIT 4.2 (*Solo mujeres* / *Mi facultad*).
            3. **Paso 3 (Viajes):** Revisa conductores verificados `@cuc.edu.co`, tarifas por cupo y calificaciones.
            4. **Paso 4 (Aporte):** Valida el desglose de gasolina + parqueadero dividido entre pasajeros (SIT 1.3).
            5. **Paso 5 (En Camino):** Simula monitoreo GPS, alerta de emergencia/silenciosa (SIT 2.2), aviso de llegada (SIT 3.1) y calificación obligatoria (SIT 3.2).
            """
        )

if st.session_state.paso == 2:
    st.markdown(
        '<div style="text-align:center;"><div class="preview-pill"><span class="green-dot"></span> Vista previa interactiva de la App</div></div>',
        unsafe_allow_html=True,
    )

st.markdown(
    """
    <div class="phone-shell">
        <div class="phone-notch-bar">
            <span>06:30 AM</span>
            <div class="notch-pill"></div>
            <span>📶 📡 🔋</span>
        </div>
        <div class="phone-screen">
    """,
    unsafe_allow_html=True,
)

if st.session_state.paso == 1:
    st.markdown(
        """
        <div style="text-align:center; margin-bottom: 14px;">
            <div style="width:54px; height:54px; border-radius:16px; background:#c8102e; color:#fff;
                        font-weight:800; font-size:17px; display:inline-flex; align-items:center;
                        justify-content:center; margin-bottom:8px;">
                UniRide
            </div>
            <div style="font-size:21px; font-weight:800; color:#0f172a;">UniRide CUC</div>
            <div class="app-muted">Viajes compartidos institucional CUC</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="app-label">Rol en la comunidad:</div>', unsafe_allow_html=True)
    r_col1, r_col2 = st.columns(2)
    with r_col1:
        if st.button(
            "Pasajero",
            key="btn_rol_pasajero",
            type="primary" if st.session_state.rol == "Pasajero" else "secondary",
            use_container_width=True,
        ):
            st.session_state.rol = "Pasajero"
            st.rerun()
    with r_col2:
        if st.button(
            "Conductor",
            key="btn_rol_conductor",
            type="primary" if st.session_state.rol == "Conductor" else "secondary",
            use_container_width=True,
        ):
            st.session_state.rol = "Conductor"
            st.rerun()

    st.markdown('<div class="app-label" style="margin-top:10px;">Correo institucional CUC</div>', unsafe_allow_html=True)
    correo_input = st.text_input(
        "Correo institucional CUC",
        value=st.session_state.correo,
        label_visibility="collapsed",
    )
    st.session_state.correo = correo_input.strip()
    st.markdown(
        '<div class="app-muted" style="margin-top:-6px; margin-bottom:10px;">SIT 1.1 (Sustracción): Entrar solo con código al correo @cuc.edu.co (Sin clave).</div>',
        unsafe_allow_html=True,
    )

    if st.button("➤ Enviarme el código de acceso", key="btn_enviar_otp", type="primary", use_container_width=True):
        if st.session_state.correo.lower().endswith("@cuc.edu.co"):
            st.session_state.otp_enviado = True
            st.session_state.otp_codigo = str(random.randint(100000, 999999))
        else:
            st.warning("Ingresa un correo institucional válido terminado en @cuc.edu.co.")

    if st.session_state.otp_enviado:
        st.info(f"Código OTP enviado a **{st.session_state.correo}**: **{st.session_state.otp_codigo}**")

    st.markdown('<div class="app-label" style="margin-top:10px;">Contacto familiar de confianza</div>', unsafe_allow_html=True)
    contacto_input = st.text_input(
        "Contacto familiar de confianza",
        value=st.session_state.contacto_confianza,
        label_visibility="collapsed",
    )
    st.session_state.contacto_confianza = contacto_input
    st.markdown(
        '<div class="app-muted" style="margin-top:-6px; margin-bottom:14px;">Recibirá avisos automáticos de arrival (SIT 3.1) y SOS (SIT 2.2).</div>',
        unsafe_allow_html=True,
    )

    if st.button("Ingresar a UniRide →", key="btn_ingresar_uniride", use_container_width=True):
        if not st.session_state.correo.lower().endswith("@cuc.edu.co"):
            st.error("Debes usar un correo @cuc.edu.co para continuar.")
        else:
            ir_a_paso(2)
            st.rerun()

elif st.session_state.paso == 2:
    st.markdown(
        f"""
        <div class="app-card" style="display:flex; justify-content:space-between; align-items:center;">
            <div>
                <div style="font-size:16px; font-weight:800; color:#0f172a;">Hola, Estudiante CUC</div>
                <div class="app-muted">{st.session_state.rol} · Verificado @cuc.edu.co</div>
            </div>
            <div style="width:36px; height:36px; border-radius:50%; background:#fee2e2; color:#c8102e;
                        display:flex; align-items:center; justify-content:center; font-weight:700;">
                🎓
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    m_col1, m_col2 = st.columns(2)
    with m_col1:
        if st.button(
            "Buscar viaje",
            key="btn_modo_buscar",
            type="primary" if st.session_state.modo_busqueda == "Buscar viaje" else "secondary",
            use_container_width=True,
        ):
            st.session_state.modo_busqueda = "Buscar viaje"
            st.rerun()
    with m_col2:
        if st.button(
            "Publicar viaje",
            key="btn_modo_publicar",
            type="primary" if st.session_state.modo_busqueda == "Publicar viaje" else "secondary",
            use_container_width=True,
        ):
            st.session_state.modo_busqueda = "Publicar viaje"
            st.rerun()

    st.markdown('<div class="app-label" style="margin-top:8px;">Origen del trayecto</div>', unsafe_allow_html=True)
    origenes = [
        "Soledad (Calle 30 / Hipódromo)",
        "Malambo (Caracolí / Vía Oriental)",
        "Barranquilla Norte (Alto Prado)",
        "Barranquilla Centro (Murillo)",
    ]
    st.session_state.origen_seleccionado = st.selectbox(
        "Origen del trayecto",
        origenes,
        index=origenes.index(st.session_state.origen_seleccionado)
        if st.session_state.origen_seleccionado in origenes
        else 0,
        label_visibility="collapsed",
    )

    st.markdown('<div class="app-label" style="margin-top:8px;">Destino Fijo</div>', unsafe_allow_html=True)
    st.text_input(
        "Destino Fijo",
        value="Universidad de la Costa (CUC - Cl. 58 #55-66)",
        disabled=True,
        label_visibility="collapsed",
    )

    st.markdown('<div class="app-label" style="margin-top:8px;">Hora programada de salida</div>', unsafe_allow_html=True)
    h_col1, h_col2 = st.columns([2.2, 1])
    with h_col1:
        st.session_state.hora_salida = st.text_input(
            "Hora programada de salida",
            value=st.session_state.hora_salida,
            label_visibility="collapsed",
        )
    with h_col2:
        jornada_label = "🌙 Nocturno" if st.session_state.jornada == "Nocturno" else "☀️ Diurno"
        if st.button(jornada_label, key="btn_jornada", use_container_width=True):
            st.session_state.jornada = "Diurno" if st.session_state.jornada == "Nocturno" else "Nocturno"
            st.rerun()

    st.markdown(
        """
        <div style="display:flex; justify-content:space-between; align-items:center; margin-top:10px; margin-bottom:6px;">
            <span class="app-label">SIT 4.2 - Filtros de preferencia</span>
            <span style="background:#f3e8ff; color:#7e22ce; font-size:11px; font-weight:700; padding:2px 8px; border-radius:999px;">División</span>
        </div>
        """,
        unsafe_allow_html=True,
    )
    f_col1, f_col2 = st.columns(2)
    with f_col1:
        st.session_state.solo_mujeres = st.checkbox("♀ Solo mujeres", value=st.session_state.solo_mujeres)
    with f_col2:
        st.session_state.mi_facultad = st.checkbox("🎓 Mi facultad (Ingeniería)", value=st.session_state.mi_facultad)

    origen_corto = st.session_state.origen_seleccionado.split(" ")[0]
    st.markdown(
        f"""
        <div class="map-box">
            <div style="display:flex; justify-content:space-between; align-items:center;">
                <span style="font-weight:700; font-size:13px;">Mapa de Rutas CUC</span>
                <span style="background:#c8102e; color:#fff; font-size:11px; font-weight:700; padding:3px 9px; border-radius:999px;">
                    {origen_corto} → CUC
                </span>
            </div>
            <div class="route-dots"></div>
            <div style="background:#24334d; padding:7px 10px; border-radius:8px; font-size:12px; color:#cbd5e1;">
                Vía principal: Corredor directo a la CUC
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.session_state.modo_busqueda == "Buscar viaje":
        if st.button("Ver viajes disponibles", key="btn_ver_viajes", type="primary", use_container_width=True):
            ir_a_paso(3)
            st.rerun()
    else:
        if st.button("Publicar mi ruta a la CUC", key="btn_publicar_ruta", type="primary", use_container_width=True):
            st.session_state.viaje_publicado = f"Ruta publicada desde {st.session_state.origen_seleccionado} ({st.session_state.hora_salida})."
            st.success(st.session_state.viaje_publicado)

elif st.session_state.paso == 3:
    origen_corto = st.session_state.origen_seleccionado.split(" ")[0]
    head_l, head_r = st.columns([3, 1])
    with head_l:
        st.markdown(
            f"""
            <div style="font-size:18px; font-weight:800; color:#0f172a;">Viajes disponibles</div>
            <div class="app-muted">Origen: {origen_corto} · Destino: CUC · Horario: {st.session_state.hora_salida}</div>
            """,
            unsafe_allow_html=True,
        )
    with head_r:
        if st.button("Modificar", key="btn_modificar_top", use_container_width=True):
            ir_a_paso(2)
            st.rerun()

    st.markdown(
        f'<div style="margin:8px 0;"><span style="background:#e2e8f0; color:#1e293b; font-size:12px; font-weight:600; padding:4px 10px; border-radius:8px;">Origen: {origen_corto}</span></div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div style="background:#0f172a; color:#fff; border-radius:10px; padding:8px 12px;
                    display:flex; justify-content:space-between; align-items:center; font-size:12px; margin-bottom:12px;">
            <span style="font-weight:700;">Rutas CUC en tiempo real</span>
            <span style="background:#1e293b; padding:2px 8px; border-radius:6px; color:#cbd5e1;">Verificados @cuc</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    viajes_filtrados = []
    for v in VIAJES_BASE:
        if st.session_state.solo_mujeres and v["genero"] != "Femenino":
            continue
        if st.session_state.mi_facultad and v["facultad"] != "Ingenieria":
            continue
        viajes_filtrados.append(v)

    if not viajes_filtrados:
        st.info("No hay viajes con esos filtros exactos. Mostrando todos los viajes disponibles:")
        viajes_filtrados = VIAJES_BASE

    for v in viajes_filtrados:
        precio_txt = format_precio_corto(v["aporte"])
        st.markdown(
            f"""
            <div class="app-card">
                <div style="display:flex; justify-content:space-between; align-items:flex-start;">
                    <div style="display:flex; gap:10px; align-items:center;">
                        <div class="avatar-circle">{v["iniciales"]}</div>
                        <div>
                            <div style="font-weight:800; font-size:14px; color:#0f172a;">{v["conductor"]}</div>
                            <div class="app-muted">{v["facultad"]} · {v["genero"]}</div>
                        </div>
                    </div>
                    <div style="text-align:right;">
                        <div style="font-weight:800; font-size:15px; color:#0f172a;">{precio_txt}</div>
                        <div class="app-muted">por cupo</div>
                    </div>
                </div>
                <div style="background:#f8fafc; border-radius:10px; padding:8px 10px; margin:10px 0;
                            display:flex; justify-content:space-between; align-items:center;">
                    <div>
                        <div style="font-weight:700; font-size:12.5px; color:#0f172a;">{v["ruta_corta"]}</div>
                        <div class="app-muted">{v["horario"]} · {v["cupos"]} cupos</div>
                    </div>
                    <div style="color:#d97706; font-weight:800; font-size:13px;">{v["rating"]}</div>
                </div>
                <div style="display:flex; justify-content:space-between; align-items:center; font-size:12px;">
                    <span style="color:#0284c7; font-weight:600;">✓ Verificado @cuc.edu.co (SIT 2.1)</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button(f"Ver detalle → ({v['conductor']})", key=f"btn_detalle_{v['id']}", use_container_width=True):
            st.session_state.viaje_id = v["id"]
            ir_a_paso(4)
            st.rerun()

    if st.button("← Modificar la búsqueda", key="btn_modificar_abajo", use_container_width=True):
        ir_a_paso(2)
        st.rerun()

elif st.session_state.paso == 4:
    if st.button("← Volver a la lista", key="btn_volver_lista"):
        ir_a_paso(3)
        st.rerun()

    viaje = next((v for v in VIAJES_BASE if v["id"] == st.session_state.viaje_id), VIAJES_BASE[0])
    total_viaje = viaje["gasolina"] + viaje["parqueadero"]

    st.markdown(
        """
        <div style="font-size:18px; font-weight:800; color:#0f172a; margin-bottom:8px;">Detalle del viaje seleccionado</div>
        <div class="map-box">
            <div style="display:flex; justify-content:space-between; align-items:center;">
                <span style="background:#334155; padding:3px 9px; border-radius:6px; font-size:11.5px; font-weight:600;">Punto de encuentro seguro</span>
                <span style="font-size:11.5px; color:#cbd5e1;">Destino: CUC</span>
            </div>
            <div class="route-dots"></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        f"""
        <div class="app-card">
            <div style="display:flex; justify-content:space-between; align-items:center;">
                <div style="display:flex; gap:10px; align-items:center;">
                    <div class="avatar-circle">{viaje["iniciales_detalle"]}</div>
                    <div>
                        <div style="font-weight:800; font-size:14px; color:#0f172a;">{viaje["conductor"]}</div>
                        <div class="app-muted">{viaje["facultad"]} · {viaje["genero"]}</div>
                    </div>
                </div>
                <div style="text-align:right;">
                    <div style="color:#d97706; font-weight:800; font-size:13px;">{viaje["rating"]}</div>
                    <span style="background:#dcfce7; color:#15803d; font-size:11px; font-weight:700; padding:2px 8px; border-radius:999px;">✓ Verificado</span>
                </div>
            </div>
            <hr style="margin:10px 0; border:none; border-top:1px solid #f1f5f9;">
            <div style="font-size:12px; font-weight:700; color:#1e293b;">SIT 2.1: Conductor y vehículo verificados</div>
            <div class="app-muted" style="margin-top:4px;">Carné CUC validado · Placa: {viaje["placa"]}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
