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
NOVIA_COMPLETO = "Jesus Yudith Lupu Salinas"
NOVIO_COMPLETO = "Enrique Jannier Boy Vasquez"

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
    "nombre": "Templo San Miguel Arcángel",
    "direccion": "César Manrique (WX46+QRR), Trujillo",
    "hora": "11:00 a.m.",
    "foto": "iglesia.jpg",
    # Texto que se busca en Google Maps (para el mapa y la ruta)
    "maps_busqueda": "Templo San Miguel Arcángel, César Manrique, Trujillo",
    "maps_link": "https://share.google/5vCUY11ttJBytSvsL",
}

RECEPCION = {
    "titulo": "Recepción",
    "nombre": "Wayas Eventos Restaurant",
    "direccion": "Av. Metropolitana I Mz C1 Lote 11, Trujillo",
    "hora": "Al término de la ceremonia",
    "foto": "wayas.jpg",
    "maps_busqueda": "Wayas Eventos Restaurant, Av. Metropolitana, Trujillo",
    "maps_link": "https://maps.google.com/?cid=2457636824722230989",
}

# ---------------------------------------------------------------
# Fotos (carpeta static/) y video (Google Drive)
# ---------------------------------------------------------------
FOTO_PORTADA = "portada.jpg"         # fondo de la portada en computadora
FOTO_PORTADA_CELULAR = "portada.jpg" # fondo de la portada en celular
FOTO_FONDO_CUENTA = "foto8.jpg"      # fondo de la cuenta regresiva
FOTO_FONDO_FECHA = "foto6.jpg"       # fondo de "Separa la fecha"
GALERIA = ["foto7.jpg", "foto2.jpg", "foto5.jpg", "foto3.jpg", "foto4.jpg", "foto6.jpg", "foto1.jpg", "foto8.jpg"]

# El video debe estar compartido como "Cualquier persona con el enlace -> Lector"
VIDEO_DRIVE_ID = "1xhEdnblNTN3f-3bzKwETwGozlZiW8DAa"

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
