"""
CONFIGURACIÓN DE LA BODA
========================
Edita SOLO este archivo para cambiar nombres, lugares, fotos y textos.
"""
from datetime import datetime

# ---------------------------------------------------------------
# Novios
# ---------------------------------------------------------------
NOVIA_CORTO = "Yudith"
NOVIO_CORTO = "Jannier"
NOVIA_COMPLETO = "Jesús Yudith Lupu Salinas"
NOVIO_COMPLETO = "Enrique Jannier Boy Vásquez"

# ---------------------------------------------------------------
# Fecha y hora (hora de Perú)
# ---------------------------------------------------------------
FECHA_BODA = datetime(2027, 2, 27, 11, 0)          # 27 feb 2027, 11:00 a.m.
FECHA_TEXTO = "Sábado 27 de febrero de 2027"
ZONA_UTC_OFFSET = "-05:00"                         # Lima
FECHA_LIMITE_CONFIRMACION = "31 de enero de 2027"

# ---------------------------------------------------------------
# Lugares
# ---------------------------------------------------------------
IGLESIA = {
    "titulo": "Ceremonia religiosa",
    "nombre": "Iglesia San Miguel Arcángel",
    "direccion": "Escribe aquí la dirección y ciudad de la iglesia",
    "hora": "11:00 a.m.",
    # Texto que se busca en Google Maps: agrega la ciudad, ej. "Iglesia San Miguel Arcángel, Piura"
    "maps_busqueda": "Iglesia San Miguel Arcángel Perú",
    # Opcional: pega aquí el enlace de Google Maps de la iglesia
    "maps_link": "",
}

RECEPCION = {
    "titulo": "Recepción",
    "nombre": "Local Wayas",
    "direccion": "Escribe aquí la dirección del local Wayas",
    "hora": "Al término de la ceremonia",
    "maps_busqueda": "Local Wayas",
    "maps_link": "https://share.google/SggfgAtrVpIBAf1dT",
}

# ---------------------------------------------------------------
# Fotos (carpeta static/) y video (Google Drive)
# ---------------------------------------------------------------
FOTO_PORTADA = "foto7.jpg"           # fondo de la portada en computadora
FOTO_PORTADA_CELULAR = "foto1.jpg"   # fondo de la portada en celular (vertical)
FOTO_FONDO_CUENTA = "foto8.jpg"      # fondo de la cuenta regresiva
FOTO_FONDO_FECHA = "foto6.jpg"       # fondo de "Separa la fecha"
GALERIA = ["foto1.jpg", "foto2.jpg", "foto3.jpg", "foto4.jpg", "foto5.jpg", "foto6.jpg"]

# El video debe estar compartido como "Cualquier persona con el enlace -> Lector"
VIDEO_DRIVE_ID = "1drnim0KKal49LHKRHKGjB_42Wrafzdqo"

# ---------------------------------------------------------------
# Invitados
# ---------------------------------------------------------------
CAPACIDAD_TOTAL = 100        # número máximo de invitados (suma de pases)
PREFIJO_TELEFONO = "51"      # Perú, para los enlaces de WhatsApp

# ---------------------------------------------------------------
# Textos
# ---------------------------------------------------------------
FRASE = "El amor es paciente, es bondadoso… todo lo sufre, todo lo cree, todo lo espera, todo lo soporta."
FRASE_AUTOR = "1 Corintios 13"
TEXTO_INVITACION = (
    "Con la bendición de Dios y de nuestros padres, tenemos el honor de "
    "invitarte a celebrar nuestra unión en matrimonio. Tu presencia hará "
    "este día aún más especial."
)
DRESS_CODE = "Formal / Elegante"
MENSAJE_WHATSAPP = (
    "¡Hola {nombre}! 💍 Con mucha alegría te invitamos a nuestra boda el "
    "sábado 27 de febrero de 2027. Hemos reservado {pases} {lugares} para ti. "
    "Aquí está tu invitación y puedes confirmar tu asistencia: {enlace}\n"
    "— Yudith & Jannier"
)
