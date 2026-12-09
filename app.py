"""
Invitación de boda Yudith & Jannier — 27/02/2027
Ejecutar:            streamlit run app.py
Invitación personal: http://localhost:8501/?inv=CODIGO
Panel de novios:     http://localhost:8501/?admin=1
"""
from pathlib import Path
from urllib.parse import quote

import streamlit as st

import config as C
import db

BASE = Path(__file__).parent
NOMBRES = f"{C.NOVIA_CORTO} &amp; {C.NOVIO_CORTO}"

st.set_page_config(page_title=f"Boda {C.NOVIA_CORTO} & {C.NOVIO_CORTO}", page_icon="💍",
                   layout="centered", initial_sidebar_state="collapsed")


# ------------------------------------------------------------------
# Utilidades
# ------------------------------------------------------------------
def css():
    st.markdown(f"<style>{(BASE / 'assets/style.css').read_text(encoding='utf-8')}</style>",
                unsafe_allow_html=True)


def foto(nombre: str) -> str:
    """Ruta pública de una foto en static/ (Streamlit la sirve en /app/static/)."""
    return f"app/static/{nombre}"


def secret(clave, defecto=None):
    try:
        return st.secrets.get(clave, defecto)
    except Exception:
        return defecto


def url_app() -> str:
    return secret("APP_URL", "http://localhost:8501").rstrip("/")


def enlace_invitacion(codigo: str) -> str:
    return f"{url_app()}/?inv={codigo}"


def enlace_whatsapp(fila) -> str:
    pases = int(fila["pases"])
    texto = C.MENSAJE_WHATSAPP.format(nombre=fila["nombre"], pases=pases,
                                      lugares="lugar" if pases == 1 else "lugares",
                                      enlace=enlace_invitacion(fila["codigo"]))
    tel = db.limpiar_telefono(fila.get("telefono") or "")
    if tel and len(tel) == 9:
        tel = C.PREFIJO_TELEFONO + tel
    return f"https://wa.me/{tel}?text={quote(texto)}"


def mapa_embed(busqueda): return f"https://maps.google.com/maps?q={quote(busqueda)}&z=15&output=embed"
def mapa_link(l): return l["maps_link"] or f"https://www.google.com/maps/search/?api=1&query={quote(l['maps_busqueda'])}"
def waze_link(l): return f"https://waze.com/ul?q={quote(l['maps_busqueda'])}&navigate=yes"


def titulo(texto, sub=""):
    st.markdown(f"<div class='seccion'><div class='titulo'>{texto}</div>"
                f"{f'<p class=subtitulo>{sub}</p>' if sub else ''}"
                "<div class='divisor'>✦ ✦ ✦</div></div>", unsafe_allow_html=True)


INICIO_UTC, FIN_UTC = "20270227T160000Z", "20270228T040000Z"   # 11:00 -> 23:00 Lima


def google_calendar_url():
    det = f"Ceremonia: {C.IGLESIA['nombre']} {C.IGLESIA['hora']}\nRecepción: {C.RECEPCION['nombre']}"
    return ("https://calendar.google.com/calendar/render?action=TEMPLATE"
            f"&text={quote(f'Boda {C.NOVIA_CORTO} & {C.NOVIO_CORTO}')}&dates={INICIO_UTC}/{FIN_UTC}"
            f"&details={quote(det)}&location={quote(C.IGLESIA['nombre'] + ', ' + C.IGLESIA['direccion'])}")


def archivo_ics():
    return "\r\n".join([
        "BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Boda//ES", "BEGIN:VEVENT",
        f"UID:boda-{INICIO_UTC}@yudith-jannier", f"DTSTAMP:{INICIO_UTC}",
        f"DTSTART:{INICIO_UTC}", f"DTEND:{FIN_UTC}",
        f"SUMMARY:Boda {C.NOVIA_CORTO} & {C.NOVIO_CORTO}",
        f"LOCATION:{C.IGLESIA['nombre']}\\, {C.IGLESIA['direccion']}",
        f"DESCRIPTION:Ceremonia {C.IGLESIA['hora']} - Recepción en {C.RECEPCION['nombre']}",
        "BEGIN:VALARM", "TRIGGER:-P1D", "ACTION:DISPLAY", "DESCRIPTION:Mañana es la boda",
        "END:VALARM", "END:VEVENT", "END:VCALENDAR"])


# ------------------------------------------------------------------
# Secciones
# ------------------------------------------------------------------
def hero():
    st.markdown(f"""
    <style>
      .hero {{ background-image:url('{foto(C.FOTO_PORTADA)}'); }}
      @media (max-width: 700px) {{ .hero {{ background-image:url('{foto(C.FOTO_PORTADA_CELULAR)}'); background-position:72% center; }} }}
    </style>
    <div class="hero"><div class="hero-content">
      <div class="pre">¡Nos casamos!</div>
      <h1>{C.NOVIA_CORTO} <span>&amp;</span> {C.NOVIO_CORTO}</h1>
      <div class="fecha">27 · 02 · 2027</div>
      <div class="scroll">DESLIZA ↓</div>
    </div></div>""", unsafe_allow_html=True)


def tarjeta_personal(inv):
    if not inv:
        return
    pases = int(inv["pases"])
    st.markdown(f"""
    <div class="personal">
      <div class="para">Esta invitación es para</div>
      <div class="quien">{inv['nombre']}</div>
      <div class="pases">Hemos reservado {pases} {'lugar' if pases == 1 else 'lugares'} en tu honor</div>
    </div>""", unsafe_allow_html=True)


def banda_cuenta_regresiva():
    """Frase + cuenta regresiva sobre una foto, en un solo bloque."""
    fecha_iso = C.FECHA_BODA.strftime("%Y-%m-%dT%H:%M:%S") + C.ZONA_UTC_OFFSET
    st.iframe(f"""
    <link href="https://fonts.googleapis.com/css2?family=Great+Vibes&family=Cormorant+Garamond:ital,wght@0,600;1,500&family=Montserrat&display=swap" rel="stylesheet">
    <style>
      body{{margin:0;background:transparent}}
      .w{{position:relative;border-radius:20px;overflow:hidden;padding:44px 18px 40px;text-align:center;color:#fff;
          background:linear-gradient(rgba(25,18,10,.55),rgba(25,18,10,.65)),url('{foto(C.FOTO_FONDO_CUENTA)}') center/cover}}
      .f{{font-family:'Cormorant Garamond',serif;font-style:italic;font-size:22px;max-width:640px;margin:0 auto}}
      .a{{font:13px Montserrat,sans-serif;letter-spacing:.25em;color:#E9DBC2;margin:10px 0 26px}}
      .t{{font-family:'Great Vibes',cursive;font-size:40px;margin:0 0 14px}}
      .cd{{display:flex;justify-content:center;gap:12px;flex-wrap:wrap}}
      .b{{background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.45);border-radius:16px;width:84px;padding:12px 0}}
      .n{{font-family:'Cormorant Garamond',serif;font-size:38px;line-height:1}}
      .l{{font:11px Montserrat,sans-serif;letter-spacing:.2em;color:#f3ece2;margin-top:6px}}
      @media(max-width:420px){{.cd{{gap:8px}}.b{{width:68px}}.n{{font-size:30px}}.l{{font-size:10px;letter-spacing:.1em}}}}
    </style>
    <div class="w">
      <p class="f">“{C.FRASE}”</p><p class="a">{C.FRASE_AUTOR.upper()}</p>
      <p class="t">Faltan</p>
      <div class="cd">
        <div class="b"><div class="n" id="d">0</div><div class="l">DÍAS</div></div>
        <div class="b"><div class="n" id="h">0</div><div class="l">HORAS</div></div>
        <div class="b"><div class="n" id="m">0</div><div class="l">MIN</div></div>
        <div class="b"><div class="n" id="s">0</div><div class="l">SEG</div></div>
      </div>
    </div>
    <script>
      const meta=new Date("{fecha_iso}").getTime(),p=n=>String(n).padStart(2,'0');
      function t(){{let r=Math.max(0,meta-Date.now());const d=Math.floor(r/864e5);r%=864e5;
        const h=Math.floor(r/36e5);r%=36e5;const m=Math.floor(r/6e4);r%=6e4;
        document.getElementById('d').textContent=d;document.getElementById('h').textContent=p(h);
        document.getElementById('m').textContent=p(m);document.getElementById('s').textContent=p(Math.floor(r/1000));}}
      t();setInterval(t,1000);
    </script>""", height=430)


def invitacion():
    titulo("Te invitamos", C.TEXTO_INVITACION)
    st.markdown(f"<p style='text-align:center'><span class='nombres-completos'>{C.NOVIA_COMPLETO}</span><br>"
                f"<span class='y'>&amp;</span><br><span class='nombres-completos'>{C.NOVIO_COMPLETO}</span></p>",
                unsafe_allow_html=True)
    banda_cuenta_regresiva()


def galeria():
    titulo("Nuestra historia", "Algunos momentos que nos trajeron hasta aquí")
    slides = "".join(
        f"<div class='s' style=\"--img:url('{foto(f)}')\"><img src='{foto(f)}' alt='Yudith y Jannier' "
        f"loading='{'eager' if i < 2 else 'lazy'}'></div>" for i, f in enumerate(C.GALERIA))
    puntos = "".join(f"<button class='d' aria-label='Foto {i + 1}'></button>" for i in range(len(C.GALERIA)))
    st.iframe(f"""
    <style>
      *{{box-sizing:border-box}} body{{margin:0;background:transparent;font-family:sans-serif}}
      .c{{position:relative;height:calc(100vh - 34px);border-radius:18px;overflow:hidden;background:#2b231c}}
      .t{{display:flex;height:100%;overflow-x:auto;scroll-snap-type:x mandatory;scroll-behavior:smooth;scrollbar-width:none}}
      .t::-webkit-scrollbar{{display:none}}
      .s{{position:relative;flex:0 0 100%;height:100%;scroll-snap-align:center;display:grid;place-items:center;overflow:hidden}}
      .s::before{{content:"";position:absolute;inset:-30px;background:var(--img) center/cover;filter:blur(24px) brightness(.55)}}
      .s img{{position:relative;max-width:100%;max-height:100%;object-fit:contain;display:block;box-shadow:0 10px 40px rgba(0,0,0,.4)}}
      .n{{position:absolute;top:50%;transform:translateY(-50%);width:46px;height:46px;border-radius:50%;border:0;cursor:pointer;
          background:rgba(255,255,255,.85);color:#B08D57;font-size:26px;line-height:46px;box-shadow:0 4px 14px rgba(0,0,0,.25)}}
      .n:hover{{background:#fff}} .p{{left:12px}} .x{{right:12px}}
      .ds{{display:flex;justify-content:center;gap:8px;height:34px;align-items:center}}
      .d{{width:9px;height:9px;border-radius:50%;border:0;padding:0;background:#E9DBC2;cursor:pointer;transition:.3s}}
      .d.on{{background:#B08D57;width:24px;border-radius:6px}}
    </style>
    <div class="c"><div class="t" id="t">{slides}</div>
      <button class="n p" id="prev" aria-label="Anterior">‹</button>
      <button class="n x" id="next" aria-label="Siguiente">›</button></div>
    <div class="ds" id="ds">{puntos}</div>
    <script>
    {{
      const t=document.getElementById('t'), ds=[...document.querySelectorAll('.d')], N=ds.length;
      const idx=()=>Math.round(t.scrollLeft/t.clientWidth);
      const ir=i=>t.scrollTo({{left:((i+N)%N)*t.clientWidth,behavior:'smooth'}});
      const marcar=()=>ds.forEach((d,j)=>d.classList.toggle('on',j===idx()));
      document.getElementById('prev').onclick=()=>{{ir(idx()-1);reinicia()}};
      document.getElementById('next').onclick=()=>{{ir(idx()+1);reinicia()}};
      ds.forEach((d,j)=>d.onclick=()=>{{ir(j);reinicia()}});
      t.addEventListener('scroll',marcar,{{passive:true}}); marcar();
      let auto; const reinicia=()=>{{clearInterval(auto);auto=setInterval(()=>ir(idx()+1),4500)}};
      t.addEventListener('pointerdown',reinicia); reinicia();
      document.addEventListener('keydown',e=>{{if(e.key==='ArrowLeft')ir(idx()-1);if(e.key==='ArrowRight')ir(idx()+1)}});
    }}
    </script>""", height=560)

    st.markdown("<p class='subtitulo' style='text-align:center;margin-top:2rem'>Nuestro video</p>",
                unsafe_allow_html=True)
    _, centro, _ = st.columns([1, 2, 1])
    with centro:
        st.iframe(f"https://drive.google.com/file/d/{C.VIDEO_DRIVE_ID}/preview", height=680)


def tarjeta_lugar(l, icono):
    st.markdown(f"""
    <div class="tarjeta"><img class="foto-lugar" src="{foto(l['foto'])}" alt="{l['nombre']}">
      <div class="icono">{icono}</div><h3>{l['titulo']}</h3>
      <div class="lugar">{l['nombre']}</div>
      <div style="color:#6b645c;font-size:.9rem">{l['direccion']}</div>
      <div class="hora">🕚 {l['hora']}</div><br>
      <a class="boton lleno" href="{mapa_link(l)}" target="_blank">📍 Google Maps</a>
      <a class="boton" href="{waze_link(l)}" target="_blank">🚗 Waze</a>
    </div>""", unsafe_allow_html=True)


def lugares():
    titulo("¿Cuándo y dónde?", C.FECHA_TEXTO)
    c1, c2 = st.columns(2, gap="large")
    with c1: tarjeta_lugar(C.IGLESIA, "⛪")
    with c2: tarjeta_lugar(C.RECEPCION, "🥂")
    st.markdown(f"<p style='text-align:center;margin-top:1.5rem'>👗 <b>Código de vestimenta:</b> {C.DRESS_CODE}</p>",
                unsafe_allow_html=True)


def croquis():
    titulo("Croquis", "Cómo llegar de la iglesia a la recepción")
    st.markdown(f"""
    <div class="croquis-box">
    <svg viewBox="0 0 800 260" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Montserrat, sans-serif">
      <rect width="800" height="260" fill="#FBF8F3" rx="14"/>
      <g stroke="#ece4d6" stroke-width="14"><line x1="0" y1="70" x2="800" y2="70"/><line x1="0" y1="200" x2="800" y2="200"/>
        <line x1="250" y1="0" x2="250" y2="260"/><line x1="550" y1="0" x2="550" y2="260"/></g>
      <path d="M130 150 C 260 40, 420 240, 560 120 S 660 110, 680 130" fill="none" stroke="#1F4FB8"
            stroke-width="5" stroke-dasharray="12 9" stroke-linecap="round"/>
      <circle cx="130" cy="150" r="44" fill="#fff" stroke="#B08D57" stroke-width="3"/>
      <text x="130" y="165" font-size="40" text-anchor="middle">⛪</text>
      <text x="130" y="222" font-size="15" text-anchor="middle" fill="#2F2B28" font-weight="600">{C.IGLESIA['nombre']}</text>
      <text x="130" y="242" font-size="13" text-anchor="middle" fill="#B08D57">1 · Ceremonia {C.IGLESIA['hora']}</text>
      <circle cx="680" cy="130" r="44" fill="#fff" stroke="#B08D57" stroke-width="3"/>
      <text x="680" y="145" font-size="40" text-anchor="middle">🥂</text>
      <text x="680" y="202" font-size="15" text-anchor="middle" fill="#2F2B28" font-weight="600">{C.RECEPCION['nombre']}</text>
      <text x="680" y="222" font-size="13" text-anchor="middle" fill="#B08D57">2 · Recepción</text>
      <text x="400" y="36" font-size="14" text-anchor="middle" fill="#6b645c">🚗 Sigue la ruta · croquis referencial</text>
    </svg></div>""", unsafe_allow_html=True)
    st.write("")
    t1, t2 = st.tabs([f"⛪ {C.IGLESIA['nombre']}", f"🥂 {C.RECEPCION['nombre']}"])
    with t1: st.iframe(mapa_embed(C.IGLESIA["maps_busqueda"]), height=360)
    with t2: st.iframe(mapa_embed(C.RECEPCION["maps_busqueda"]), height=360)
    ruta = ("https://www.google.com/maps/dir/?api=1"
            f"&origin={quote(C.IGLESIA['maps_busqueda'])}&destination={quote(C.RECEPCION['maps_busqueda'])}")
    st.markdown(f"<p style='text-align:center'><a class='boton azul' href='{ruta}' target='_blank'>"
                "🧭 Ver ruta Iglesia → Recepción</a></p>", unsafe_allow_html=True)


def separa_fecha():
    st.markdown(f"""
    <div class="banda-foto" style="background-image:url('{foto(C.FOTO_FONDO_FECHA)}')">
      <div class="titulo">Separa la fecha</div>
      <p class="subtitulo">{C.FECHA_TEXTO} · {C.IGLESIA['hora']}</p>
      <p style="margin-top:1.4rem"><a class="boton lleno" href="{google_calendar_url()}" target="_blank">📅 Agregar a Google Calendar</a></p>
    </div>""", unsafe_allow_html=True)
    st.write("")
    _, c, _ = st.columns([1, 2, 1])
    c.download_button("🍎 Agregar en iPhone / Outlook", archivo_ics(), file_name="boda-yudith-jannier.ics",
                      mime="text/calendar", width="stretch")


# ------------------------------------------------------------------
# Confirmación (solo con enlace de invitación)
# ------------------------------------------------------------------
def rsvp(inv):
    titulo("Confirma tu asistencia", f"Por favor confírmanos antes del {C.FECHA_LIMITE_CONFIRMACION}")

    if not inv:
        st.info("💌 Para confirmar, abre el **enlace personal** que te enviamos por WhatsApp. "
                "Si tienes tu código de invitación, escríbelo aquí:")
        cod = st.text_input("Código de invitación", max_chars=8, placeholder="Ej. K7PX9A").strip().upper()
        if st.button("Abrir mi invitación") and cod:
            if db.obtener(cod):
                st.query_params["inv"] = cod
                st.rerun()
            st.error("No encontramos ese código. Revísalo o escríbenos.")
        return

    pases = int(inv["pases"])
    if st.session_state.pop("rsvp_ok", None) or (inv["respondio"] and not st.session_state.get("editar")):
        if inv["asistira"]:
            st.success(f"✅ **{inv['nombre']}**, ya confirmaste **{inv['personas']} "
                       f"{'persona' if inv['personas'] == 1 else 'personas'}**. ¡Te esperamos el 27 de febrero! 💍")
        else:
            st.warning(f"Registramos que **{inv['nombre']}** no podrá asistir. ¡Te extrañaremos! 💛")
        if st.button("Cambiar mi respuesta"):
            st.session_state["editar"] = True
            st.rerun()
        return

    with st.form("rsvp"):
        st.markdown(f"**{inv['nombre']}** · {pases} {'pase' if pases == 1 else 'pases'}")
        va = st.radio("¿Nos acompañarás? *", ["¡Sí, ahí estaré! 🎉", "No podré asistir 😢"],
                      index=0 if inv["asistira"] in (None, True) else 1, horizontal=True)
        personas = st.number_input(f"¿Cuántas personas asistirán? (máximo {pases})", min_value=1,
                                   max_value=pases, value=min(max(1, inv["personas"] or pases), pases), step=1)
        acompanantes = st.text_area("Nombres de quienes asistirán", value=inv["acompanantes"] or "", height=80)
        restriccion = st.text_input("¿Alguna restricción alimentaria o alergia?", value=inv["restriccion"] or "")
        mensaje = st.text_area("Mensaje para los novios 💌", value=inv["mensaje"] or "", height=90)
        enviado = st.form_submit_button("Enviar confirmación")

    if enviado:
        db.responder(inv["codigo"], va.startswith("¡Sí"), personas, acompanantes, restriccion, mensaje)
        st.session_state["editar"] = False
        st.session_state["rsvp_ok"] = True
        if va.startswith("¡Sí"):
            st.balloons()
        st.rerun()


# ------------------------------------------------------------------
# Panel de los novios (?admin=1)
# ------------------------------------------------------------------
def panel_admin():
    st.title("💍 Panel de invitados")
    if not st.session_state.get("admin"):
        pwd = st.text_input("Contraseña", type="password")
        if st.button("Entrar"):
            if pwd == secret("ADMIN_PASSWORD", "boda2027"):
                st.session_state["admin"] = True
                st.rerun()
            st.error("Contraseña incorrecta")
        return

    df = db.listar()
    asignados = int(df["pases"].sum()) if not df.empty else 0
    confirmados = int(df.loc[df["asistira"] == True, "personas"].sum()) if not df.empty else 0  # noqa: E712
    pendientes = int((~df["respondio"].astype(bool)).sum()) if not df.empty else 0
    no_van = int((df["asistira"] == False).sum()) if not df.empty else 0  # noqa: E712

    c = st.columns(4)
    c[0].metric("Pases asignados", f"{asignados} / {C.CAPACIDAD_TOTAL}")
    c[1].metric("Personas confirmadas", confirmados)
    c[2].metric("Invitaciones sin responder", pendientes)
    c[3].metric("No asistirán", no_van)
    st.progress(min(1.0, confirmados / C.CAPACIDAD_TOTAL), text=f"{confirmados} de {C.CAPACIDAD_TOTAL} confirmados")

    tab1, tab2, tab3 = st.tabs(["➕ Crear invitaciones", "📋 Lista y enlaces", "✏️ Editar / eliminar"])

    with tab1:
        with st.form("nueva", clear_on_submit=True):
            nombre = st.text_input("Nombre en la invitación *", placeholder="Ej. Familia Pérez García / Tía Rosa")
            col1, col2 = st.columns(2)
            pases = col1.number_input("Pases (personas)", 1, 10, 2)
            tel = col2.text_input("Celular (opcional, para WhatsApp)", placeholder="987654321")
            ok = st.form_submit_button("Crear invitación")
        if ok:
            if not nombre.strip():
                st.error("Escribe el nombre.")
            elif asignados + pases > C.CAPACIDAD_TOTAL:
                st.error(f"Superarías los {C.CAPACIDAD_TOTAL} invitados (quedan {C.CAPACIDAD_TOTAL - asignados} pases).")
            else:
                cod = db.crear_invitacion(nombre, pases, tel)
                st.session_state["aviso"] = (f"✅ Invitación creada para **{nombre.strip()}** "
                                             f"({pases} pases). Enlace: {enlace_invitacion(cod)}")
                st.rerun()
        if "aviso" in st.session_state:
            st.success(st.session_state.pop("aviso"))

        st.markdown("**Cargar muchas a la vez** — archivo CSV con columnas `nombre,pases,telefono`")
        archivo = st.file_uploader("Subir CSV", type="csv")
        if archivo is not None and st.button("Importar"):
            import pandas as pd
            datos = pd.read_csv(archivo, dtype=str).fillna("")
            total_nuevo = asignados + datos["pases"].astype(int).sum()
            if total_nuevo > C.CAPACIDAD_TOTAL:
                st.error(f"El archivo suma {total_nuevo} pases en total; el máximo es {C.CAPACIDAD_TOTAL}.")
            else:
                for _, r in datos.iterrows():
                    db.crear_invitacion(r["nombre"], int(r["pases"]), r.get("telefono", ""))
                st.success(f"Se importaron {len(datos)} invitaciones.")
                st.rerun()

    with tab2:
        if df.empty:
            st.info("Aún no hay invitaciones. Créalas en la primera pestaña.")
        else:
            vista = df.copy()
            vista["enlace"] = vista["codigo"].map(enlace_invitacion)
            vista["whatsapp"] = vista.apply(enlace_whatsapp, axis=1)
            vista["estado"] = vista.apply(lambda r: "⏳ Pendiente" if not r["respondio"]
                                          else ("✅ Asiste" if r["asistira"] else "❌ No asiste"), axis=1)
            filtro = st.radio("Mostrar", ["Todos", "⏳ Pendiente", "✅ Asiste", "❌ No asiste"], horizontal=True)
            if filtro != "Todos":
                vista = vista[vista["estado"] == filtro]
            st.dataframe(
                vista[["nombre", "pases", "estado", "personas", "whatsapp", "enlace", "acompanantes",
                       "restriccion", "mensaje", "telefono", "codigo"]],
                hide_index=True, width="stretch",
                column_config={
                    "whatsapp": st.column_config.LinkColumn("Enviar", display_text="📲 WhatsApp"),
                    "enlace": st.column_config.LinkColumn("Enlace de invitación"),
                    "personas": st.column_config.NumberColumn("Confirmados"),
                })
            st.download_button("⬇️ Descargar lista (Excel CSV)",
                               vista.drop(columns=["whatsapp"]).to_csv(index=False).encode("utf-8-sig"),
                               "invitados.csv", "text/csv")

    with tab3:
        if not df.empty:
            id_ = st.selectbox("Invitación", df["id"],
                               format_func=lambda i: df.loc[df.id == i, "nombre"].iat[0])
            fila = df[df.id == id_].iloc[0]
            with st.form("editar"):
                n = st.text_input("Nombre", fila["nombre"])
                p = st.number_input("Pases", 1, 10, int(fila["pases"]))
                t = st.text_input("Celular", fila["telefono"] or "")
                guardar = st.form_submit_button("Guardar cambios")
            if guardar:
                db.editar_invitacion(int(id_), n, p, t)
                st.rerun()
            if st.button("🗑️ Eliminar esta invitación"):
                db.eliminar(int(id_))
                st.rerun()

    if st.button("Cerrar sesión"):
        st.session_state["admin"] = False
        st.rerun()


# ------------------------------------------------------------------
# Main
# ------------------------------------------------------------------
css()
params = st.query_params
if params.get("admin") == "1":
    panel_admin()
else:
    inv = db.obtener(params.get("inv", ""))
    hero()
    tarjeta_personal(inv)
    invitacion()
    galeria()
    lugares()
    croquis()
    separa_fecha()
    rsvp(inv)
    st.markdown(f"<div class='pie'>Con amor,<br><span class='nombres'>{NOMBRES}</span><br>27 · 02 · 2027</div>",
                unsafe_allow_html=True)
