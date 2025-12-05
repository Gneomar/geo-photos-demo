# GeoPhotos - Sistema de Gestión de Fotos GPS y Planos Georreferenciados

## 📋 Descripción

Aplicación web completa desarrollada con Django que permite:

- ✅ Subir fotos y extraer automáticamente coordenadas GPS desde EXIF
- ✅ Visualizar fotos en un mapa interactivo con Leaflet.js
- ✅ Subir planos y georreferenciarlos usando Leaflet.DistortableImage
- ✅ Ver todos los elementos en un mapa principal
- ✅ Generación automática de miniaturas
- ✅ Galería de fotos
- ✅ Validación de formatos de archivo

## 🚀 Instalación y Ejecución

### 1. Instalar dependencias

```bash
pip install -r ../requirements.txt
```

### 2. Crear migraciones

```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Crear superusuario (opcional)

```bash
python manage.py createsuperuser
```

### 4. Ejecutar servidor de desarrollo

```bash
python manage.py runserver
```

### 5. Acceder a la aplicación

Abre tu navegador en: `http://localhost:8000`

- **Dashboard**: http://localhost:8000/
- **Mapa Principal**: http://localhost:8000/map/
- **Subir Foto**: http://localhost:8000/photos/upload/
- **Subir Plano**: http://localhost:8000/plans/upload/
- **Admin**: http://localhost:8000/admin/

## 📁 Estructura del Proyecto

```
web/
├── core/                   # Configuración del proyecto Django
│   ├── settings.py        # Configuración principal
│   ├── urls.py            # URLs principales
│   └── wsgi.py
├── home/                   # Aplicación principal
│   ├── models.py          # Modelos Photo y PlanOverlay
│   ├── views.py           # Vistas de la aplicación
│   ├── urls.py            # URLs de la app
│   ├── admin.py           # Configuración del admin
│   ├── utils.py           # Utilidades para EXIF
│   └── templates/home/    # Templates HTML
│       ├── base.html
│       ├── index.html
│       ├── map.html
│       ├── upload_photo.html
│       ├── photo_detail.html
│       ├── photo_list.html
│       ├── photo_gallery.html
│       ├── upload_plan.html
│       ├── plan_list.html
│       └── georeference_plan.html
├── media/                  # Archivos subidos (se crea automáticamente)
├── static/                 # Archivos estáticos
├── db.sqlite3             # Base de datos SQLite
└── manage.py
```

## 🗂️ Modelos

### Photo
- `image`: Imagen principal
- `thumbnail`: Miniatura (generada automáticamente)
- `latitude`: Latitud GPS extraída de EXIF
- `longitude`: Longitud GPS extraída de EXIF
- `capture_date`: Fecha de captura de la foto
- `uploaded_at`: Fecha de subida

### PlanOverlay
- `name`: Nombre del plano
- `image`: Archivo de imagen del plano
- `vertex1_lat/lon`: Coordenadas del vértice superior izquierdo
- `vertex2_lat/lon`: Coordenadas del vértice superior derecho
- `vertex3_lat/lon`: Coordenadas del vértice inferior derecho
- `vertex4_lat/lon`: Coordenadas del vértice inferior izquierdo
- `created_at`: Fecha de creación
- `updated_at`: Última actualización

## 🛠️ Funcionalidades

### 1. Subida de Fotos
- Formatos soportados: JPG, JPEG, PNG
- Extracción automática de GPS desde EXIF usando Pillow y exifread
- Generación automática de miniaturas (200x200px)
- Advertencia si la foto no tiene GPS

### 2. Visualización en Mapa
- Mapa interactivo con OpenStreetMap
- Marcadores para cada foto con GPS
- Popup con miniatura, coordenadas y enlace a detalles
- Opción de ver en Google Maps

### 3. Georreferenciación de Planos
- Subida de planos en PNG/JPG
- Editor interactivo con Leaflet.DistortableImage
- Ajuste de 4 vértices arrastrando sobre el mapa
- Rotación, movimiento y distorsión
- Guardado de coordenadas en base de datos

### 4. Mapa Principal
- Visualización conjunta de fotos y planos
- Planos superpuestos con transparencia
- Control de capas
- Escala métrica
- Ajuste automático de vista

### 5. Galería
- Vista en cuadrícula de todas las fotos
- Indicador de GPS disponible
- Vista de miniaturas

### 6. Admin de Django
- Gestión completa de fotos y planos
- Vista previa de imágenes
- Filtros por fecha
- Búsqueda

## 🌐 Tecnologías Utilizadas

### Backend
- **Django 5.0.3**: Framework web
- **Pillow 10.2.0**: Procesamiento de imágenes y EXIF
- **exifread 3.0.0**: Extracción de metadatos EXIF GPS

### Frontend
- **Bootstrap 5.3**: Framework CSS
- **Bootstrap Icons**: Iconos
- **Leaflet.js 1.9.4**: Mapas interactivos
- **Leaflet.DistortableImage 1.3.0**: Georreferenciación de planos
- **OpenStreetMap**: Tiles del mapa

### Base de Datos
- **SQLite3**: Base de datos (por defecto)

## 📝 Uso

### Subir una Foto con GPS

1. Ve a "Subir Foto" en el menú
2. Selecciona una foto con metadatos GPS
3. El sistema extraerá automáticamente las coordenadas
4. Podrás ver la foto en el mapa

### Georreferenciación de Planos

1. Ve a "Subir Plano" en el menú
2. Ingresa un nombre descriptivo
3. Selecciona la imagen del plano
4. **PASO 1**: Selecciona ubicación preliminar haciendo clic en el mapa
5. Confirma la ubicación (se crea cuadrado de ~100m)
6. **PASO 2**: Ajusta los 4 vértices arrastrando los marcadores de colores:
   - 🔴 Rojo - Superior Izquierdo
   - 🔵 Azul - Superior Derecho
   - 🟢 Verde - Inferior Derecho
   - 🟠 Naranja - Inferior Izquierdo
7. La imagen del plano se ajusta en tiempo real
8. Haz clic en "Guardar Georreferenciación"

### Ver el Mapa Principal

1. Ve a "Mapa" en el menú
2. Verás todas las fotos con marcadores azules
3. Los planos georreferenciados aparecen superpuestos
4. Haz clic en los marcadores para ver detalles

## ⚙️ Configuración

### Ubicación por Defecto

Todos los mapas están configurados para mostrar **Lima, Perú** por defecto:
- Latitud: -12.0464
- Longitud: -77.0428

Para cambiar la ubicación inicial, edita las coordenadas en los templates:
- `templates/home/select_plan_location.html`
- `templates/home/map.html`

### Cambiar el idioma y zona horaria

En `core/settings.py`:

```python
LANGUAGE_CODE = 'es-mx'
TIME_ZONE = 'America/Mexico_City'
```

### Configurar base de datos PostgreSQL

En `core/settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'geophotos',
        'USER': 'tu_usuario',
        'PASSWORD': 'tu_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

## 🐛 Solución de Problemas

### Las fotos no muestran GPS

- Verifica que las fotos tengan metadatos EXIF GPS
- Algunas apps de cámara no guardan GPS por defecto
- Usa fotos tomadas con el GPS activado

### Error al generar miniaturas

- Verifica que Pillow esté instalado correctamente
- Asegúrate de que la carpeta `media/` tenga permisos de escritura

### Los planos no se ven en el mapa

- Verifica que hayas guardado la georreferenciación
- Revisa que las coordenadas sean válidas

## 📄 Licencia

Este proyecto es de código abierto.

## 👨‍💻 Autor

Desarrollado con Django y ❤️
