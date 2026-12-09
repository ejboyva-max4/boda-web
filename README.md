# 💍 Boda Yudith & Jannier — 27 de febrero de 2027

Invitación web con **enlace personal por invitado** y confirmación de asistencia guardada en
una **base de datos**. Hecha con Python + Streamlit.

- Portada con foto, nombres completos, frase y cuenta regresiva.
- Galería de fotos y video.
- Iglesia San Miguel Arcángel (11:00 a.m.) y recepción en el Local Wayas, con croquis, mapas, Google Maps y Waze.
- Botones para agregar la fecha a Google Calendar o iPhone/Outlook.
- **Confirmación solo con enlace personal**: `https://tu-app.streamlit.app/?inv=K7PX9A`.
  El invitado ve su nombre y sus pases ("Hemos reservado 3 lugares") y no puede confirmar más personas que sus pases.
- **Panel de novios** (`?admin=1`): crear invitaciones, enviarlas por WhatsApp con un clic,
  ver quién confirmó, quién falta, alergias y mensajes, y descargar la lista para Excel. Nunca deja pasar de 100 invitados.

---

## PARTE 1 — Programas que necesitas (una sola vez)

1. **Python 3.11 o superior**: https://www.python.org/downloads/
   En Windows, marca la casilla **"Add Python to PATH"** al instalar.
2. **Git**: https://git-scm.com/downloads
3. **Visual Studio Code**: https://code.visualstudio.com/
   Dentro de VS Code instala la extensión **Python** (de Microsoft).
4. Cuentas gratis en **GitHub** (https://github.com), **Supabase** (https://supabase.com)
   y **Streamlit Community Cloud** (https://share.streamlit.io, entra con tu GitHub).

## PARTE 2 — Abrir y probar en Visual Studio Code

1. Descomprime `boda-web.zip`.
2. VS Code → **File → Open Folder…** → elige la carpeta `boda-web`.
3. Abre la terminal: **Terminal → New Terminal**.
4. Crea un entorno virtual e instala lo necesario:

   **Windows (PowerShell):**
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
   Si PowerShell no deja activar el entorno, ejecuta una vez
   `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` y vuelve a intentar.

   **Mac / Linux:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
5. Ejecuta la página:
   ```bash
   streamlit run app.py
   ```
   Se abre en `http://localhost:8501`. En tu computadora los datos se guardan en el archivo `boda.db`.
6. Prueba el flujo completo:
   - Entra a `http://localhost:8501/?admin=1` (clave `boda2027`) y crea una invitación.
   - En la pestaña **Lista y enlaces**, abre el enlace de esa invitación y confirma.
   - Vuelve al panel: verás la confirmación.

> Para cambiar textos, lugares o fotos edita **`config.py`**. Las fotos están en la carpeta **`static/`**
> (`foto1.jpg` … `foto8.jpg`). Si reemplazas una foto, usa el mismo nombre de archivo.

## PARTE 3 — Base de datos en la nube (Supabase)

En Streamlit Cloud el archivo `boda.db` se borra cada vez que la app se reinicia, así que
para la página publicada usamos una base PostgreSQL gratuita:

1. En https://supabase.com → **New project**. Nombre: `boda`. Crea una contraseña
   de base de datos y **guárdala**. Región: *South America (São Paulo)*.
2. Cuando termine de crearse, pulsa **Connect** (arriba) → pestaña **Connection string** →
   **Transaction pooler** → copia la URI. Se ve así:
   `postgresql://postgres.abcd:[YOUR-PASSWORD]@aws-0-sa-east-1.pooler.supabase.com:6543/postgres`
3. Reemplaza `[YOUR-PASSWORD]` por tu contraseña (sin corchetes).
4. Las tablas no hay que crearlas: la app las crea sola la primera vez que se abre.

*(Opcional)* Para usar Supabase también en tu computadora, copia
`.streamlit/secrets.toml.example` como `.streamlit/secrets.toml` y llena los datos.

## PARTE 4 — Subir el proyecto a GitHub

1. En GitHub → **New repository** → nombre `boda-web` → **Public** →
   **sin** README → **Create repository**.
2. En la terminal de VS Code (dentro de la carpeta `boda-web`):
   ```bash
   git init
   git add .
   git commit -m "Invitación de boda Yudith y Jannier"
   git branch -M main
   git remote add origin https://github.com/TU_USUARIO/boda-web.git
   git push -u origin main
   ```
   La primera vez, Git pedirá iniciar sesión en GitHub (se abre el navegador).
3. Revisa en GitHub que **no** aparezcan `secrets.toml` ni `boda.db`
   (el archivo `.gitignore` los excluye).

Cada vez que cambies algo:
```bash
git add .
git commit -m "Describe el cambio"
git push
```
Streamlit Cloud actualiza la página sola en uno o dos minutos.

## PARTE 5 — Publicar en Streamlit Community Cloud

1. https://share.streamlit.io → **Create app** → **Deploy a public app from GitHub**.
2. Repository: `TU_USUARIO/boda-web` · Branch: `main` · Main file path: `app.py`.
3. **App URL**: escribe un nombre bonito, por ejemplo `boda-yudith-jannier`.
4. **Advanced settings → Secrets**, pega (con tus datos reales):
   ```toml
   APP_URL = "https://boda-yudith-jannier.streamlit.app"
   DATABASE_URL = "postgresql://postgres.abcd:TU_CLAVE@aws-0-sa-east-1.pooler.supabase.com:6543/postgres"
   ADMIN_PASSWORD = "una-clave-que-solo-ustedes-sepan"
   ```
   `APP_URL` tiene que ser exactamente la dirección de tu app, porque con ella se arman los enlaces que reciben los invitados.
5. **Deploy**. Espera unos minutos.

## PARTE 6 — Enviar las invitaciones

1. Abre `https://boda-yudith-jannier.streamlit.app/?admin=1` e ingresa tu clave.
2. **Crear invitaciones**: una por familia o persona, con el número de pases y su celular.
   Para cargar muchas a la vez, sube un CSV como `invitados_ejemplo.csv`
   (puedes hacerlo en Excel: *Guardar como → CSV UTF-8*).
3. **Lista y enlaces** → botón **📲 WhatsApp** de cada invitado: se abre WhatsApp con el
   mensaje y el enlace personal listos para enviar.
4. Revisa en el mismo panel quién confirmó, quién falta, las alergias y los mensajes.
   Descarga la lista para el local con **Descargar lista**.

> Streamlit Cloud "duerme" la app si nadie la abre en varios días. El primer invitado que entre
> después verá un botón para despertarla, y en unos segundos carga normalmente.

## Estructura

```
boda-web/
├── app.py                     # página, confirmación y panel
├── config.py                  # ← nombres, lugares, textos, fotos
├── db.py                      # base de datos
├── assets/style.css           # diseño
├── static/foto1..8.jpg        # fotos
├── invitados_ejemplo.csv      # modelo para carga masiva
├── requirements.txt
└── .streamlit/
    ├── config.toml
    └── secrets.toml.example
```
