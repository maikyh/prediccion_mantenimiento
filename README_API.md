# 🚀 API de Dataset de Mantenimiento de Vehículos

API REST para servir el dataset de predicción de mantenimiento de vehículos, permitiendo acceso remoto sin necesidad de descargar el archivo CSV completo.

## 📋 Características

- ✅ Acceso al dataset completo en formato CSV o JSON
- ✅ Endpoint de información del dataset (shape, columnas, estadísticas)
- ✅ Endpoint para obtener muestras aleatorias
- ✅ Documentación interactiva (Swagger UI)
- ✅ CORS habilitado para acceso desde navegadores
- ✅ Cache en memoria para mejor rendimiento

## 🚀 Inicio Rápido

### 1. Ejecutar Localmente

```bash
# Instalar dependencias
pip install -r requirements_api.txt

# Ejecutar la API
python api_dataset.py
```

La API estará disponible en: `http://localhost:8000`

### 2. Probar la API

Abre tu navegador en: `http://localhost:8000`

O prueba los endpoints:
- `http://localhost:8000/health` - Verificar estado
- `http://localhost:8000/dataset/info` - Información del dataset
- `http://localhost:8000/docs` - Documentación interactiva

## 📚 Endpoints Disponibles

### `GET /`
Página de bienvenida con documentación

### `GET /health`
Verificar que la API está funcionando
```json
{
  "status": "healthy",
  "timestamp": "2024-11-23T10:30:00",
  "dataset_loaded": true,
  "dataset_shape": {
    "rows": 50000,
    "columns": 20
  }
}
```

### `GET /dataset/info`
Obtener información detallada del dataset
```json
{
  "shape": {
    "rows": 50000,
    "columns": 20
  },
  "columns": ["Vehicle_ID", "Mileage", ...],
  "dtypes": {...},
  "target_distribution": {
    "0": 14824,
    "1": 35176
  }
}
```

### `GET /dataset`
Descargar el dataset completo en formato CSV

### `GET /dataset/json`
Obtener el dataset completo en formato JSON

### `GET /dataset/sample?n=100`
Obtener una muestra aleatoria de `n` filas (máximo 10,000)

## 💻 Uso desde Python

### Opción 1: Cargar como CSV (más rápido)

```python
import pandas as pd

# Cargar dataset completo desde la API
API_URL = "http://localhost:8000"  # Cambiar por tu URL de producción
df = pd.read_csv(f"{API_URL}/dataset")

print(f"Dataset cargado: {df.shape}")
```

### Opción 2: Cargar como JSON

```python
import pandas as pd
import requests

API_URL = "http://localhost:8000"  # Cambiar por tu URL de producción

# Cargar dataset completo
response = requests.get(f"{API_URL}/dataset/json")
df = pd.DataFrame(response.json())

print(f"Dataset cargado: {df.shape}")
```

### Opción 3: Cargar solo una muestra (para pruebas rápidas)

```python
import pandas as pd
import requests

API_URL = "http://localhost:8000"  # Cambiar por tu URL de producción

# Cargar solo 1000 filas
response = requests.get(f"{API_URL}/dataset/sample?n=1000")
data = response.json()
df = pd.DataFrame(data['data'])

print(f"Muestra cargada: {df.shape}")
```

### Obtener información sin descargar el dataset

```python
import requests

API_URL = "http://localhost:8000"

# Obtener info del dataset
response = requests.get(f"{API_URL}/dataset/info")
info = response.json()

print(f"Filas: {info['shape']['rows']:,}")
print(f"Columnas: {info['shape']['columns']}")
print(f"Distribución de target: {info['target_distribution']}")
```

## 🌐 Deployment en la Nube (GRATIS)

### Opción 1: Render.com (Recomendado - 100% Gratis)

1. **Crear cuenta en Render.com**
   - Ve a https://render.com y crea una cuenta gratuita

2. **Crear nuevo Web Service**
   - Click en "New +" → "Web Service"
   - Conecta tu repositorio de GitHub

3. **Configuración del servicio**
   ```
   Name: vehicle-maintenance-api
   Region: Oregon (US West)
   Branch: main
   Runtime: Python 3
   Build Command: pip install -r requirements_api.txt
   Start Command: python api_dataset.py
   Instance Type: Free
   ```

4. **Variables de entorno** (opcional)
   - No se necesitan variables especiales

5. **Deploy**
   - Click en "Create Web Service"
   - Render automáticamente hará el deploy
   - Tu API estará disponible en: `https://vehicle-maintenance-api.onrender.com`

**⚠️ Nota:** La versión gratuita de Render "duerme" después de 15 minutos de inactividad. La primera petición después del sleep puede tardar ~30 segundos.

### Opción 2: Railway.app (Gratis con $5 de crédito)

1. **Crear cuenta en Railway**
   - Ve a https://railway.app y crea una cuenta

2. **Nuevo proyecto**
   - Click en "New Project" → "Deploy from GitHub repo"
   - Selecciona tu repositorio

3. **Configuración**
   ```
   Build Command: pip install -r requirements_api.txt
   Start Command: python api_dataset.py
   ```

4. **Deploy**
   - Railway detectará automáticamente Python
   - Tu API estará disponible en una URL tipo: `https://tu-proyecto.up.railway.app`

### Opción 3: Fly.io (500 horas gratis al mes)

1. **Instalar Fly CLI**
   ```bash
   curl -L https://fly.io/install.sh | sh
   ```

2. **Login y crear app**
   ```bash
   fly auth login
   fly launch
   ```

3. **Configurar fly.toml** (se crea automáticamente)
   ```toml
   [build]
   
   [http_service]
     internal_port = 8000
     force_https = true
   
   [[services]]
     protocol = "tcp"
     internal_port = 8000
   ```

4. **Deploy**
   ```bash
   fly deploy
   ```

### Opción 4: PythonAnywhere (Gratis limitado)

1. Crea cuenta en https://www.pythonanywhere.com
2. Sube tu código y dataset
3. Configura un Web App con Flask/FastAPI
4. Tu API estará en: `https://tu-usuario.pythonanywhere.com`

**Limitaciones:** Solo 100k peticiones al día en plan gratuito.

## 🔧 Configuración para Producción

### Crear archivo `Procfile` (para Heroku/Render)

```
web: uvicorn api_dataset:app --host 0.0.0.0 --port $PORT
```

### Crear archivo `runtime.txt` (opcional)

```
python-3.11.0
```

### Modificar `api_dataset.py` para producción

Si usas Render/Railway/Heroku, modifica el final del archivo:

```python
if __name__ == "__main__":
    import uvicorn
    import os
    
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
```

## 📝 Uso en tu Notebook

Una vez que tu API esté hosteada, modifica tu notebook:

```python
# ANTES (local):
df = pd.read_csv('vehicle_maintenance_data_noisy.csv')

# DESPUÉS (API):
API_URL = "https://tu-api.onrender.com"  # Tu URL de producción
df = pd.read_csv(f"{API_URL}/dataset")

# O con verificación de errores:
import requests
try:
    df = pd.read_csv(f"{API_URL}/dataset")
    print(f"✅ Dataset cargado desde API: {df.shape}")
except Exception as e:
    print(f"❌ Error al cargar desde API: {e}")
    print("Cargando desde archivo local...")
    df = pd.read_csv('vehicle_maintenance_data_noisy.csv')
```

## 🎯 Ventajas de usar la API

1. ✅ **No necesitas compartir archivos grandes**: La maestra solo necesita la URL
2. ✅ **Siempre actualizado**: Si actualizas el dataset, todos acceden a la última versión
3. ✅ **Fácil de compartir**: Solo una URL en lugar de un archivo de 5+ MB
4. ✅ **Menos espacio en disco**: No ocupas espacio en GitHub
5. ✅ **Acceso controlado**: Puedes agregar autenticación si lo necesitas

## 🔒 Agregar Autenticación (Opcional)

Si quieres proteger tu API con una clave:

```python
from fastapi import Header, HTTPException

API_KEY = "tu-clave-secreta"

async def verify_api_key(x_api_key: str = Header()):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="API Key inválida")
    return x_api_key

# Agregar a tus endpoints:
@app.get("/dataset")
async def get_dataset_csv(api_key: str = Depends(verify_api_key)):
    # ... resto del código
```

Y usarla desde Python:

```python
headers = {"X-API-Key": "tu-clave-secreta"}
df = pd.read_csv(f"{API_URL}/dataset", storage_options={'User-Agent': 'pandas', **headers})
```

## 🐛 Troubleshooting

### Error: "No se encontró el archivo"
- Asegúrate de que `vehicle_maintenance_data_noisy.csv` esté en el mismo directorio que `api_dataset.py`
- Para deployment, debes incluir el CSV en tu repositorio

### Error: "ModuleNotFoundError"
- Instala las dependencias: `pip install -r requirements_api.txt`

### API muy lenta
- Considera usar `pandas.read_parquet()` en lugar de CSV (más rápido)
- Agrega cache de Redis para peticiones frecuentes
- Usa plan de pago si necesitas más recursos

## 📊 Límites de la Versión Gratuita

| Plataforma | Límite de peticiones | Uptime | RAM | Storage |
|------------|---------------------|--------|-----|---------|
| Render.com | Ilimitadas* | 750h/mes | 512MB | 10GB |
| Railway | Ilimitadas* | $5 crédito | 512MB | 5GB |
| Fly.io | Ilimitadas* | 500h/mes | 256MB | 3GB |
| PythonAnywhere | 100k/día | 24/7 | Limitada | 512MB |

*\*Sujeto a límites de CPU/RAM de plan gratuito*

## 🤝 Contribuciones

Si mejoras la API, considera:
- Agregar paginación para datasets muy grandes
- Implementar filtros por columnas
- Agregar endpoints para estadísticas específicas
- Implementar rate limiting

## 📄 Licencia

Este código es de uso libre para fines educativos.

---

**¿Preguntas?** Abre un issue o contacta al equipo de desarrollo.

