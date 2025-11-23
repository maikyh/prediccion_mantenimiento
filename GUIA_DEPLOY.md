# 🚀 Guía Paso a Paso: Hostear tu API en Render.com (GRATIS)

Esta guía te ayudará a hostear tu API de dataset en Render.com para que tu maestra pueda acceder sin necesidad de descargar el archivo.

## 📋 Requisitos Previos

1. ✅ Cuenta de GitHub (gratis)
2. ✅ Tu código subido a un repositorio de GitHub
3. ✅ Archivo `vehicle_maintenance_data_noisy.csv` incluido en el repositorio

## 🎯 Paso 1: Preparar tu Repositorio

### 1.1 Asegúrate de tener estos archivos en tu repo:

```
prediccion_mantenimiento/
├── api_dataset.py                    ← Tu API
├── vehicle_maintenance_data_noisy.csv ← Tu dataset
├── requirements_api.txt              ← Dependencias
├── Procfile                          ← Comando de inicio
└── README.md                         ← (opcional)
```

### 1.2 Verifica que `Procfile` existe y tiene este contenido:

```
web: uvicorn api_dataset:app --host 0.0.0.0 --port $PORT
```

### 1.3 Verifica que `requirements_api.txt` tiene:

```
fastapi>=0.104.0
uvicorn[standard]>=0.24.0
pandas>=1.5.0
```

### 1.4 Sube todo a GitHub

```bash
git add .
git commit -m "Agregar API para dataset"
git push origin main
```

## 🌐 Paso 2: Crear Cuenta en Render.com

1. Ve a https://render.com
2. Click en **"Get Started for Free"**
3. Regístrate con tu cuenta de GitHub (recomendado) o email
4. Confirma tu email si es necesario

## 🚀 Paso 3: Crear el Web Service

1. **En el dashboard de Render**, click en **"New +"** (arriba a la derecha)
2. Selecciona **"Web Service"**
3. Conecta tu repositorio de GitHub:
   - Si es la primera vez, autoriza Render a acceder a GitHub
   - Selecciona tu repositorio `prediccion_mantenimiento`
   - Click en **"Connect"**

## ⚙️ Paso 4: Configurar el Servicio

Llena el formulario con estos valores:

### Información Básica:
- **Name**: `vehicle-maintenance-api` (o el nombre que prefieras)
- **Region**: `Oregon (US West)` (o el más cercano a ti)
- **Branch**: `main` (o la rama donde está tu código)
- **Root Directory**: (déjalo vacío si todo está en la raíz)

### Build & Deploy:
- **Runtime**: `Python 3`
- **Build Command**: 
  ```
  pip install -r requirements_api.txt
  ```
- **Start Command**: 
  ```
  uvicorn api_dataset:app --host 0.0.0.0 --port $PORT
  ```
  *(O simplemente usa el Procfile que ya creamos)*

### Plan:
- **Instance Type**: Selecciona **"Free"** (512 MB RAM, suficiente para tu API)

### Advanced (opcional):
- No necesitas configurar nada aquí por ahora

## 🎬 Paso 5: Deploy

1. Click en **"Create Web Service"**
2. Render comenzará a construir tu aplicación
3. Verás logs en tiempo real del proceso
4. ⏱️ Espera 2-5 minutos mientras:
   - Instala dependencias
   - Inicia tu API
   - Verifica que todo funciona

## ✅ Paso 6: Verificar que Funciona

Una vez que el deploy termine, verás:

- ✅ Estado: **"Live"** (en verde)
- 🌐 URL: Algo como `https://vehicle-maintenance-api.onrender.com`

### Prueba tu API:

1. **Health Check:**
   ```
   https://tu-api.onrender.com/health
   ```
   Deberías ver: `{"status":"healthy",...}`

2. **Página principal:**
   ```
   https://tu-api.onrender.com/
   ```
   Deberías ver la página de bienvenida

3. **Documentación:**
   ```
   https://tu-api.onrender.com/docs
   ```
   Deberías ver Swagger UI con todos los endpoints

4. **Info del dataset:**
   ```
   https://tu-api.onrender.com/dataset/info
   ```
   Deberías ver información del dataset

## 📝 Paso 7: Actualizar tu Notebook

Ahora actualiza tu notebook `EDA_mantenimiento.ipynb` para usar la API:

### Opción A: Reemplazar directamente

```python
# ANTES:
df = pd.read_csv('vehicle_maintenance_data_noisy.csv')

# DESPUÉS:
API_URL = "https://tu-api.onrender.com"  # ← Cambia por tu URL
df = pd.read_csv(f"{API_URL}/dataset")
```

### Opción B: Con fallback (recomendado)

```python
import pandas as pd
import requests

# URL de tu API en producción
API_URL = "https://tu-api.onrender.com"

def cargar_dataset_desde_api():
    """Intenta cargar desde API, si falla usa archivo local"""
    try:
        print("🔄 Intentando cargar desde API...")
        df = pd.read_csv(f"{API_URL}/dataset")
        print(f"✅ Dataset cargado desde API: {df.shape}")
        return df
    except Exception as e:
        print(f"⚠️  No se pudo cargar desde API: {e}")
        print("📁 Cargando desde archivo local...")
        df = pd.read_csv('vehicle_maintenance_data_noisy.csv')
        print(f"✅ Dataset cargado desde archivo local: {df.shape}")
        return df

# Usar la función
df = cargar_dataset_desde_api()
```

## 🎓 Paso 8: Compartir con tu Maestra

Envía a tu maestra:

1. **La URL de tu API:**
   ```
   https://tu-api.onrender.com
   ```

2. **Código para usar en su notebook:**
   ```python
   import pandas as pd
   
   # Cargar dataset desde tu API
   API_URL = "https://tu-api.onrender.com"
   df = pd.read_csv(f"{API_URL}/dataset")
   
   print(f"Dataset cargado: {df.shape}")
   ```

3. **O simplemente comparte el notebook actualizado** - ya tiene la URL configurada

## ⚠️ Notas Importantes

### Sobre el Plan Gratuito de Render:

1. **Sleep después de inactividad:**
   - Si tu API no recibe peticiones por 15 minutos, se "duerme"
   - La primera petición después del sleep puede tardar ~30 segundos
   - Las siguientes peticiones son rápidas

2. **Límites:**
   - 750 horas gratis al mes (más que suficiente)
   - 512 MB RAM (suficiente para tu dataset)
   - 10 GB de almacenamiento

3. **Solución al sleep:**
   - Puedes usar servicios como UptimeRobot (gratis) para hacer ping cada 10 minutos
   - O simplemente avisa a tu maestra que la primera carga puede tardar

### Si tienes problemas:

1. **Error: "No se encontró el archivo"**
   - Verifica que `vehicle_maintenance_data_noisy.csv` esté en tu repositorio
   - Render necesita acceso al archivo

2. **Error: "Module not found"**
   - Verifica que `requirements_api.txt` tenga todas las dependencias
   - Revisa los logs de build en Render

3. **API muy lenta**
   - Normal en plan gratuito después de sleep
   - Considera usar UptimeRobot para mantenerla activa

## 🔄 Actualizar tu API

Si haces cambios:

1. Haz commit y push a GitHub:
   ```bash
   git add .
   git commit -m "Actualizar API"
   git push origin main
   ```

2. Render detectará automáticamente los cambios y hará redeploy
3. Espera 2-5 minutos para que termine

## 📊 Monitoreo

En Render puedes ver:
- Logs en tiempo real
- Uso de recursos
- Historial de deploys
- Estado del servicio

## 🎉 ¡Listo!

Tu API está hosteada y tu maestra puede acceder al dataset sin descargar nada. 

**URL de ejemplo:** `https://vehicle-maintenance-api.onrender.com`

**Para probar:** Abre `https://tu-api.onrender.com/docs` en tu navegador

---

## 🆘 ¿Necesitas Ayuda?

- **Documentación de Render:** https://render.com/docs
- **Logs de tu servicio:** Dashboard de Render → Tu servicio → Logs
- **Estado del servicio:** Dashboard de Render → Tu servicio → Events

