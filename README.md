# Conversiones API

API FastAPI + React para conversiones de temperatura.

## Requisitos

- Python 3.10+
- PostgreSQL 12+
- Node.js 16+

## Setup Backend (FastAPI)

### 1. Crea el entorno virtual

```bash
cd fastapi-project
python -m venv venv
```

### 2. Activa el entorno virtual

**Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 3. Instala dependencias

```bash
pip install -r ../requirements.txt
```

### 4. Configura las credenciales de base de datos

Copia `.env.example` a `.env`:

```bash
cp .env.example .env
```

Edita `.env` con tus credenciales reales de PostgreSQL:

```env
DB_USER=postgres
DB_PASSWORD=tu_contraseña_real
DB_HOST=localhost
DB_PORT=5432
DB_NAME=conversiones
```

> **⚠️ Importante:** El archivo `.env` está en `.gitignore` y NO será subido al repositorio.

### 5. Crea la base de datos en PostgreSQL

Ejecuta en pgAdmin o `psql`:

```sql
CREATE DATABASE conversiones;
```

Luego importa la tabla con este script SQL:

```sql
CREATE SEQUENCE IF NOT EXISTS conversiones_id_seq;

CREATE TABLE IF NOT EXISTS public.conversiones
(
    id integer NOT NULL DEFAULT nextval('conversiones_id_seq'::regclass),
    temperatura_original numeric(10,2) NOT NULL,
    resultado numeric(10,2) NOT NULL,
    tipo character varying(50) NOT NULL,
    created_at timestamp with time zone DEFAULT now(),
    CONSTRAINT conversiones_pkey PRIMARY KEY (id)
);
```

### 6. Inicia el servidor

```bash
python -m uvicorn api.main:app --reload
```

El API estará disponible en: http://127.0.0.1:8000

Documentación interactiva: http://127.0.0.1:8000/docs

## Setup Frontend (React)

### 1. Instala dependencias

```bash
cd frontend
npm install
```

### 2. Inicia el servidor de desarrollo

```bash
npm start
```

La aplicación estará en: http://localhost:3000

## Variables de entorno

### Backend (`fastapi-project/.env`)

```env
# Opción 1: URL completa (opcional)
DATABASE_URL=postgresql+pg8000://postgres:contraseña@localhost:5432/conversiones

# Opción 2: Valores individuales (recomendado)
DB_USER=postgres
DB_PASSWORD=tu_contraseña
DB_HOST=localhost
DB_PORT=5432
DB_NAME=conversiones
```

> Nunca subas `.env` al repositorio. Usa `.env.example` como referencia.

## Estructura del proyecto

```
Conversiones-temp/
├── fastapi-project/        # Backend API
│   ├── api/
│   │   ├── database/       # Configuración de BD
│   │   ├── routes/         # Rutas de la API
│   │   ├── schemas/        # Modelos Pydantic
│   │   └── main.py
│   ├── .env                # ⚠️ NO subir al repo
│   ├── .env.example        # Referencia para .env
│   ├── requirements.txt
│   └── venv/
├── frontend/               # React App
│   ├── src/
│   │   ├── pages/
│   │   ├── api/
│   │   └── App.js
│   └── package.json
└── requirements.txt        # Dependencias principales
```

## Para otros desarrolladores

Si alguien clona tu repositorio:

1. **Backend:**
   ```bash
   cd fastapi-project
   python -m venv venv
   .\venv\Scripts\Activate.ps1  # o: source venv/bin/activate
   pip install -r ../requirements.txt
   cp .env.example .env
   # Edita .env con tus credenciales
   python -m uvicorn api.main:app --reload
   ```

2. **Frontend:**
   ```bash
   cd frontend
   npm install
   npm start
   ```

## Tecnologías usadas

- **Backend:** FastAPI, SQLAlchemy, pg8000, python-dotenv
- **Frontend:** React, Axios, React Router
- **Database:** PostgreSQL
- **Server:** Uvicorn

## Notas importantes

- ✅ `.env` está en `.gitignore` (no se subirá)
- ✅ `requirements.txt` contiene todas las dependencias
- ✅ Usa `python-dotenv` para cargar variables de entorno
- ✅ El driver `pg8000` evita problemas de codificación con `psycopg2`
