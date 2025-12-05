# 🚀 Instrucciones de Ejecución - GeoPhotos

## Pasos para ejecutar la aplicación

### 1️⃣ Instalar dependencias (si no están instaladas)

```bash
cd c:\Proyectos_Python\Github\geo-photos-kurt
pip install -r src\requirements.txt
```

Las dependencias incluyen:
- Django 5.0.3
- Pillow 10.2.0 (para imágenes y EXIF)
- exifread 3.0.0 (para extracción GPS)

### 2️⃣ Navegar al directorio del proyecto web

```bash
cd src\web
```

### 3️⃣ Crear las migraciones de la base de datos

```bash
python manage.py makemigrations
```

Esto creará las migraciones para los modelos `Photo` y `PlanOverlay`.

### 4️⃣ Aplicar las migraciones

```bash
python manage.py migrate
```

Esto creará las tablas en la base de datos SQLite.

### 5️⃣ (Opcional) Crear un superusuario para el admin

```bash
python manage.py createsuperuser
```

Sigue las instrucciones para crear tu usuario administrador.

### 6️⃣ Ejecutar el servidor de desarrollo

```bash
python manage.py runserver
```

### 7️⃣ Abrir la aplicación en el navegador

Accede a: **http://localhost:8000**

## 📍 URLs disponibles

- **Inicio/Dashboard**: http://localhost:8000/
- **Mapa Principal**: http://localhost:8000/map/
- **Subir Foto**: http://localhost:8000/photos/upload/
- **Lista de Fotos**: http://localhost:8000/photos/
- **Galería**: http://localhost:8000/gallery/
- **Subir Plano**: http://localhost:8000/plans/upload/
- **Lista de Planos**: http://localhost:8000/plans/
- **Admin de Django**: http://localhost:8000/admin/

## ✨ Características implementadas

### ✅ Gestión de Fotos
- Subida de fotos JPG/PNG
- Extracción automática de GPS desde EXIF
- Extracción de fecha de captura
- Generación automática de miniaturas
- Advertencia si no hay GPS

### ✅ Mapa Interactivo
- Visualización con Leaflet.js
- Tiles de OpenStreetMap
- Marcadores para fotos con GPS
- Popup con información y miniatura
- Enlace a Google Maps

### ✅ Georreferenciación de Planos
- Subida de planos PNG/JPG
- Editor interactivo con Leaflet.DistortableImage
- Ajuste de 4 vértices arrastrando
- Rotación y distorsión
- Guardado de coordenadas (4 vértices)

### ✅ Mapa Principal Integrado
- Muestra todas las fotos con GPS
- Muestra todos los planos georreferenciados
- Control de capas
- Escala métrica
- Ajuste automático de vista

### ✅ Interfaz
- Bootstrap 5 para diseño responsive
- Bootstrap Icons
- Navegación intuitiva
- Mensajes de éxito/error
- Dashboard con estadísticas

### ✅ Admin de Django
- Gestión de fotos y planos
- Vista previa de imágenes
- Filtros y búsqueda

## 🧪 Prueba la aplicación

1. **Sube una foto con GPS**:
   - Ve a "Subir Foto"
   - Selecciona una foto tomada con GPS activado
   - El sistema extraerá lat/lon automáticamente

2. **Visualiza en el mapa**:
   - Ve a "Mapa"
   - Verás marcadores en las ubicaciones

3.### Georreferenciar un Plano

1. Ve a "Subir Plano" en el menú
2. Ingresa un nombre descriptivo
3. Selecciona la imagen del plano
4. **NUEVO**: Serás redirigido a seleccionar la ubicación preliminar
5. Haz clic en el mapa donde quieres ubicar el plano
6. Confirma la ubicación seleccionada
7. Ahora ajusta los vértices arrastrándolos
8. Usa los controles para rotar/mover si es necesario
9. Haz clic en "Guardar Georreferenciación"

4. **Ver todo integrado**:
   - Regresa al "Mapa"
   - Verás fotos y planos juntos

## 📋 Estructura de Archivos Creados

```
src/web/
├── core/
│   ├── settings.py          ✅ Configurado (INSTALLED_APPS, MEDIA, etc.)
│   └── urls.py              ✅ URLs principales + media
├── home/
│   ├── models.py            ✅ Photo y PlanOverlay
│   ├── views.py             ✅ Todas las vistas
│   ├── urls.py              ✅ URLs de la app
│   ├── admin.py             ✅ Admin configurado
│   ├── utils.py             ✅ Extracción EXIF GPS
│   └── templates/home/
│       ├── base.html        ✅ Template base
│       ├── index.html       ✅ Dashboard
│       ├── map.html         ✅ Mapa principal
│       ├── upload_photo.html        ✅
│       ├── photo_detail.html        ✅
│       ├── photo_list.html          ✅
│       ├── photo_gallery.html       ✅
│       ├── upload_plan.html         ✅
│       ├── plan_list.html           ✅
│       └── georeference_plan.html   ✅
└── README.md                ✅ Documentación completa
```

## 🎯 TODO si quieres extender

- [ ] Agregar autenticación de usuarios
- [ ] Exportar fotos a KML/GeoJSON
- [ ] Filtrar fotos por fecha/ubicación
- [ ] Búsqueda en mapa
- [ ] Eliminar fotos/planos desde la interfaz
- [ ] Soporte para más formatos de imagen
- [ ] Despliegue en producción (Heroku, Railway, etc.)

## ❓ Problemas comunes

**Error: No module named 'exifread'**
→ Ejecuta: `pip install exifread`

**Error: No module named 'PIL'**
→ Ejecuta: `pip install Pillow`

**Las fotos no muestran GPS**
→ Asegúrate de usar fotos con metadatos EXIF GPS

**Error 404 en /media/**
→ Verifica que DEBUG=True en settings.py

## 🔧 Problemas Corregidos

✅ **Error GPS**: Corregido manejo de diferentes formatos EXIF
✅ **Warning Timezone**: Las fechas ahora son timezone-aware
✅ **Miniaturas 404**: Rutas de thumbnails corregidas
✅ **Static warning**: Directorio creado

## 🆕 Mejoras Agregadas

✨ **Ubicación Preliminar de Planos**: Nuevo paso para seleccionar ubicación antes de ajustar vértices
✨ **Interfaz Mejorada**: Vista previa del plano y marcador de ubicación
✨ **Cálculo Automático**: Los vértices se calculan automáticamente alrededor del punto seleccionado

Ver detalles en: `CAMBIOS_REALIZADOS.md`

---

## ✅ La aplicación está lista para ejecutar

Solo necesitas ejecutar:
```bash
cd src\web
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

¡Y listo! 🎉
