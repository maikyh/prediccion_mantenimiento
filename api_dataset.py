"""
API para servir el Dataset de Mantenimiento de Vehículos
================================================================================

Esta API permite acceder al dataset de mantenimiento de vehículos de forma remota,
eliminando la necesidad de descargar el archivo CSV completo.

Endpoints:
- GET /: Página de bienvenida con información de la API
- GET /health: Verificar que la API está funcionando
- GET /dataset: Obtener el dataset completo en formato CSV
- GET /dataset/json: Obtener el dataset completo en formato JSON
- GET /dataset/info: Obtener información del dataset (shape, columnas, etc.)
- GET /dataset/sample?n=10: Obtener una muestra aleatoria de n filas

Autor: Sistema de Predicción de Mantenimiento
Fecha: 2024
"""

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import Response, JSONResponse, HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import os
from datetime import datetime
import json

# Crear la aplicación FastAPI
app = FastAPI(
    title="Vehicle Maintenance Dataset API",
    description="API para acceder al dataset de mantenimiento de vehículos",
    version="1.0.0"
)

# Configurar CORS para permitir peticiones desde cualquier origen
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permitir todos los orígenes
    allow_credentials=True,
    allow_methods=["*"],  # Permitir todos los métodos
    allow_headers=["*"],  # Permitir todos los headers
)

# Variables globales
DATASET_FILE = 'vehicle_maintenance_data_noisy.csv'
df_cache = None  # Cache para evitar leer el archivo en cada petición


def load_dataset():
    """Cargar el dataset desde el archivo CSV (con cache)"""
    global df_cache
    
    if df_cache is None:
        if not os.path.exists(DATASET_FILE):
            raise FileNotFoundError(f"No se encontró el archivo {DATASET_FILE}")
        
        df_cache = pd.read_csv(DATASET_FILE)
        print(f"✓ Dataset cargado: {df_cache.shape[0]:,} filas, {df_cache.shape[1]} columnas")
    
    return df_cache


# ============================================================================
# ENDPOINTS
# ============================================================================

@app.get("/", response_class=HTMLResponse)
async def root():
    """Página de bienvenida con documentación de la API"""
    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Vehicle Maintenance Dataset API</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                max-width: 1000px;
                margin: 50px auto;
                padding: 20px;
                background-color: #f5f5f5;
            }
            .container {
                background-color: white;
                padding: 30px;
                border-radius: 10px;
                box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            }
            h1 {
                color: #2c3e50;
                border-bottom: 3px solid #3498db;
                padding-bottom: 10px;
            }
            h2 {
                color: #34495e;
                margin-top: 30px;
            }
            .endpoint {
                background-color: #ecf0f1;
                padding: 15px;
                margin: 10px 0;
                border-radius: 5px;
                border-left: 4px solid #3498db;
            }
            .method {
                background-color: #3498db;
                color: white;
                padding: 3px 8px;
                border-radius: 3px;
                font-weight: bold;
                font-size: 12px;
            }
            code {
                background-color: #2c3e50;
                color: #ecf0f1;
                padding: 2px 6px;
                border-radius: 3px;
                font-family: monospace;
            }
            a {
                color: #3498db;
                text-decoration: none;
            }
            a:hover {
                text-decoration: underline;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🚗 Vehicle Maintenance Dataset API</h1>
            <p><strong>Versión:</strong> 1.0.0</p>
            <p>API para acceder al dataset de predicción de mantenimiento de vehículos sin necesidad de descargar el archivo completo.</p>
            
            <h2>📚 Endpoints Disponibles</h2>
            
            <div class="endpoint">
                <span class="method">GET</span>
                <strong><a href="/health">/health</a></strong>
                <p>Verifica que la API está funcionando correctamente.</p>
            </div>
            
            <div class="endpoint">
                <span class="method">GET</span>
                <strong><a href="/dataset/info">/dataset/info</a></strong>
                <p>Obtiene información sobre el dataset (shape, columnas, tipos de datos, estadísticas).</p>
            </div>
            
            <div class="endpoint">
                <span class="method">GET</span>
                <strong><a href="/dataset">/dataset</a></strong>
                <p>Descarga el dataset completo en formato CSV.</p>
            </div>
            
            <div class="endpoint">
                <span class="method">GET</span>
                <strong><a href="/dataset/json">/dataset/json</a></strong>
                <p>Obtiene el dataset completo en formato JSON.</p>
            </div>
            
            <div class="endpoint">
                <span class="method">GET</span>
                <strong><a href="/dataset/sample?n=100">/dataset/sample?n=100</a></strong>
                <p>Obtiene una muestra aleatoria de <code>n</code> filas en formato JSON.</p>
                <p><strong>Parámetros:</strong></p>
                <ul>
                    <li><code>n</code>: Número de filas (default: 100, máximo: 10000)</li>
                </ul>
            </div>
            
            <h2>💻 Ejemplo de uso en Python</h2>
            <pre><code>import pandas as pd

# Cargar dataset completo desde la API
df = pd.read_csv('http://tu-api-url.com/dataset')

# O cargar como JSON
import requests
response = requests.get('http://tu-api-url.com/dataset/json')
df = pd.DataFrame(response.json())

# Cargar solo una muestra
response = requests.get('http://tu-api-url.com/dataset/sample?n=1000')
df_sample = pd.DataFrame(response.json())
</code></pre>
            
            <h2>📖 Documentación Interactiva</h2>
            <p>Para ver la documentación interactiva (Swagger UI), visita: <a href="/docs">/docs</a></p>
            <p>Para ver la documentación alternativa (ReDoc), visita: <a href="/redoc">/redoc</a></p>
            
            <h2>ℹ️ Información del Dataset</h2>
            <p>Para obtener información detallada del dataset, visita: <a href="/dataset/info">/dataset/info</a></p>
        </div>
    </body>
    </html>
    """
    return html_content


@app.get("/health")
async def health_check():
    """Endpoint para verificar que la API está funcionando"""
    try:
        df = load_dataset()
        return {
            "status": "healthy",
            "timestamp": datetime.now().isoformat(),
            "dataset_loaded": True,
            "dataset_shape": {
                "rows": len(df),
                "columns": len(df.columns)
            }
        }
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={
                "status": "unhealthy",
                "timestamp": datetime.now().isoformat(),
                "error": str(e)
            }
        )


@app.get("/dataset/info")
async def get_dataset_info():
    """Obtener información del dataset"""
    try:
        df = load_dataset()
        
        # Información básica
        info = {
            "shape": {
                "rows": len(df),
                "columns": len(df.columns)
            },
            "columns": df.columns.tolist(),
            "dtypes": df.dtypes.astype(str).to_dict(),
            "memory_usage_mb": df.memory_usage(deep=True).sum() / 1024**2,
            "null_counts": df.isnull().sum().to_dict(),
            "target_variable": "Need_Maintenance",
            "target_distribution": df['Need_Maintenance'].value_counts().to_dict() if 'Need_Maintenance' in df.columns else None,
        }
        
        # Estadísticas descriptivas para variables numéricas
        numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns.tolist()
        if numeric_cols:
            info["numeric_summary"] = df[numeric_cols].describe().to_dict()
        
        # Información de variables categóricas
        categorical_cols = df.select_dtypes(include=['object']).columns.tolist()
        if categorical_cols:
            info["categorical_columns"] = categorical_cols
            info["categorical_unique_counts"] = {col: df[col].nunique() for col in categorical_cols}
        
        return info
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener información del dataset: {str(e)}")


@app.get("/dataset")
async def get_dataset_csv():
    """Obtener el dataset completo en formato CSV"""
    try:
        df = load_dataset()
        
        # Convertir DataFrame a CSV
        csv_content = df.to_csv(index=False)
        
        return Response(
            content=csv_content,
            media_type="text/csv",
            headers={
                "Content-Disposition": f"attachment; filename={DATASET_FILE}",
                "Content-Type": "text/csv; charset=utf-8"
            }
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener el dataset: {str(e)}")


@app.get("/dataset/json")
async def get_dataset_json():
    """Obtener el dataset completo en formato JSON"""
    try:
        df = load_dataset()
        
        # Convertir DataFrame a JSON (orientación: records = lista de diccionarios)
        data = df.to_dict(orient='records')
        
        return JSONResponse(content=data)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener el dataset: {str(e)}")


@app.get("/dataset/sample")
async def get_dataset_sample(n: int = Query(default=100, ge=1, le=10000)):
    """
    Obtener una muestra aleatoria del dataset
    
    Parámetros:
    - n: Número de filas a retornar (entre 1 y 10000)
    """
    try:
        df = load_dataset()
        
        # Asegurar que n no sea mayor que el tamaño del dataset
        n = min(n, len(df))
        
        # Obtener muestra aleatoria
        sample_df = df.sample(n=n, random_state=42)
        
        # Convertir a JSON
        data = sample_df.to_dict(orient='records')
        
        return JSONResponse(content={
            "sample_size": n,
            "total_rows": len(df),
            "data": data
        })
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener muestra del dataset: {str(e)}")


# ============================================================================
# INICIO DE LA APLICACIÓN
# ============================================================================

if __name__ == "__main__":
    import uvicorn
    import os
    
    print("="*80)
    print("🚀 INICIANDO API DE DATASET DE MANTENIMIENTO")
    print("="*80)
    print(f"Archivo del dataset: {DATASET_FILE}")
    print("Cargando dataset...")
    
    try:
        df = load_dataset()
        print(f"✓ Dataset cargado exitosamente")
        print(f"  - Filas: {len(df):,}")
        print(f"  - Columnas: {len(df.columns)}")
        print(f"  - Memoria: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
        
        # Obtener puerto desde variable de entorno (para deployment en cloud)
        # Si no existe, usar 8000 (para desarrollo local)
        port = int(os.environ.get("PORT", 8000))
        host = "0.0.0.0"  # Escuchar en todas las interfaces
        
        print("\n" + "="*80)
        if port == 8000:
            print("🌐 API disponible en: http://localhost:8000")
            print("📚 Documentación: http://localhost:8000/docs")
        else:
            print(f"🌐 API disponible en puerto: {port}")
            print("📚 Documentación: /docs")
        print("="*80 + "\n")
        
        # Iniciar servidor (compatible con Render, Railway, Heroku, etc.)
        uvicorn.run(app, host=host, port=port)
        
    except FileNotFoundError:
        print(f"\n❌ ERROR: No se encontró el archivo {DATASET_FILE}")
        print("   Asegúrate de que el archivo esté en el mismo directorio que este script.")
        exit(1)
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        exit(1)

