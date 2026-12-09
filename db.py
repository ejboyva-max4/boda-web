"""
Base de datos: invitaciones (un enlace por familia/persona) y sus respuestas.

- En tu computadora usa SQLite (archivo boda.db) sin configurar nada.
- En Streamlit Cloud usa PostgreSQL (Supabase, gratis): agrega DATABASE_URL
  en los "Secrets" de la app.
"""
import re
import secrets
import string
from datetime import datetime

import pandas as pd
import streamlit as st
from sqlalchemy import (Boolean, Column, DateTime, Integer, MetaData, String,
                        Table, Text, create_engine, func, select)

metadata = MetaData()

invitados = Table(
    "invitados",
    metadata,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("codigo", String(12), nullable=False, unique=True),
    Column("nombre", String(150), nullable=False),     # ej. "Familia Pérez" o "Tía Rosa"
    Column("pases", Integer, nullable=False, default=1),
    Column("telefono", String(30)),
    # respuesta
    Column("respondio", Boolean, nullable=False, default=False),
    Column("asistira", Boolean),
    Column("personas", Integer, nullable=False, default=0),
    Column("acompanantes", Text),
    Column("restriccion", String(250)),
    Column("mensaje", Text),
    Column("creado", DateTime, default=datetime.now),
    Column("respondido", DateTime),
)


def _secret(clave, por_defecto=None):
    try:
        return st.secrets.get(clave, por_defecto)
    except Exception:  # no existe secrets.toml
        return por_defecto


@st.cache_resource
def get_engine():
    url = _secret("DATABASE_URL", "sqlite:///boda.db")
    if url.startswith("postgres://"):
        url = url.replace("postgres://", "postgresql://", 1)
    engine = create_engine(url, pool_pre_ping=True)
    metadata.create_all(engine)
    return engine


def limpiar_telefono(tel: str) -> str:
    return re.sub(r"\D", "", tel or "")


def _nuevo_codigo(conn) -> str:
    alfabeto = string.ascii_uppercase + string.digits
    alfabeto = alfabeto.translate(str.maketrans("", "", "O0I1L"))  # evita confusiones
    while True:
        cod = "".join(secrets.choice(alfabeto) for _ in range(6))
        if not conn.execute(select(invitados.c.id).where(invitados.c.codigo == cod)).first():
            return cod


# ------------------------- invitaciones -------------------------
def crear_invitacion(nombre: str, pases: int, telefono: str = "") -> str:
    with get_engine().begin() as conn:
        cod = _nuevo_codigo(conn)
        conn.execute(invitados.insert().values(
            codigo=cod, nombre=nombre.strip(), pases=int(pases),
            telefono=limpiar_telefono(telefono), creado=datetime.now(),
            respondio=False, personas=0))
        return cod


def obtener(codigo: str):
    if not codigo:
        return None
    with get_engine().connect() as conn:
        fila = conn.execute(
            select(invitados).where(invitados.c.codigo == codigo.strip().upper())
        ).mappings().first()
        return dict(fila) if fila else None


def editar_invitacion(id_: int, nombre: str, pases: int, telefono: str):
    with get_engine().begin() as conn:
        conn.execute(invitados.update().where(invitados.c.id == id_).values(
            nombre=nombre.strip(), pases=int(pases), telefono=limpiar_telefono(telefono)))


def eliminar(id_: int):
    with get_engine().begin() as conn:
        conn.execute(invitados.delete().where(invitados.c.id == id_))


def pases_asignados() -> int:
    with get_engine().connect() as conn:
        return int(conn.execute(select(func.coalesce(func.sum(invitados.c.pases), 0))).scalar() or 0)


# --------------------------- respuestas -------------------------
def responder(codigo: str, asistira: bool, personas: int, acompanantes: str,
              restriccion: str, mensaje: str):
    with get_engine().begin() as conn:
        conn.execute(invitados.update().where(invitados.c.codigo == codigo).values(
            respondio=True, asistira=asistira, personas=int(personas) if asistira else 0,
            acompanantes=acompanantes.strip(), restriccion=restriccion.strip(),
            mensaje=mensaje.strip(), respondido=datetime.now()))


def listar() -> pd.DataFrame:
    with get_engine().connect() as conn:
        return pd.read_sql(select(invitados).order_by(invitados.c.nombre), conn)
