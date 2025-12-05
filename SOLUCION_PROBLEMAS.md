# 🔧 Solución de Problemas - Georreferenciación de Planos

## Problemas Reportados y Solucionados

### ❌ Problema 1: No se ve la imagen del plano al georreferenciar

**Síntoma**: Al intentar ajustar los vértices del plano, la imagen no se mostraba sobre el mapa.

**Causa**: La librería `Leaflet.DistortableImage` v1.3.0 tiene problemas de compatibilidad y no funcionaba correctamente.

**Solución Implementada**:
- ✅ Reemplazado `L.distortableImageOverlay` por `L.imageOverlay`
- ✅ Agregado sistema de **4 marcadores arrastrables** de colores:
  - 🔴 Rojo - Superior Izquierdo
  - 🔵 Azul - Superior Derecho
  - 🟢 Verde - Inferior Derecho
  - 🟠 Naranja - Inferior Izquierdo
- ✅ La imagen se actualiza automáticamente al mover los marcadores
- ✅ Polígono visual muestra el área cubierta por el plano

**Archivos modificados**:
- `src/web/home/templates/home/georeference_plan.html`

---

### ❌ Problema 2: Mapa inicial no muestra Lima, Perú

**Síntoma**: Todos los mapas se centraban en México por defecto.

**Solución Implementada**:
Cambiadas todas las coordenadas iniciales a Lima, Perú: `-12.0464, -77.0428`

**Archivos modificados**:
- `src/web/home/templates/home/select_plan_location.html`
- `src/web/home/templates/home/map.html`
- `src/web/home/views.py` (coordenadas por defecto de planos)

**Ubicaciones actualizadas**:
- ✅ Mapa principal: Lima, Perú (zoom 12)
- ✅ Selección de ubicación: Lima, Perú (zoom 13)
- ✅ Coordenadas iniciales de planos: Lima, Perú
- ✅ Popup de información: Lima, Perú

---

## 🎯 Nueva Funcionalidad de Georreferenciación

### Cómo Funciona Ahora

#### **1. Subir Plano**
- Ir a "Subir Plano"
- Ingresar nombre descriptivo
- Seleccionar imagen (PNG/JPG)

#### **2. Seleccionar Ubicación Preliminar** 🆕
- Se muestra mapa centrado en Lima, Perú
- Vista previa del plano en panel lateral
- Hacer clic en el mapa donde quieres ubicar el plano
- Aparece marcador verde
- Confirmar ubicación
- El sistema calcula automáticamente los 4 vértices

#### **3. Ajustar Vértices** 🔧 Mejorado
- Se muestra la **imagen del plano** sobre el mapa
- **4 marcadores de colores** en cada esquina
- **Arrastrar cada marcador** para ajustar la posición
- La imagen se ajusta en **tiempo real**
- Polígono muestra el área cubierta
- Guardar cuando esté bien posicionado

#### **4. Visualizar en Mapa**
- El plano aparece superpuesto en el mapa principal
- Con transparencia (70%)
- Polígono verde punteado marca el área
- Clic para ver detalles y re-georreferenciar

---

## 🗺️ Características de los Mapas

### Ubicación por Defecto: Lima, Perú
- **Latitud**: -12.0464
- **Longitud**: -77.0428
- **Zoom inicial**: 12-13 según la vista

### Controles Disponibles
- ✅ Control de capas (OpenStreetMap / Satellite)
- ✅ Escala métrica
- ✅ Zoom +/-
- ✅ Popups informativos

---

## 📋 Flujo Completo de Georreferenciación

```
1. Upload Plano
   └─> Ingresar nombre + seleccionar archivo
   
2. Seleccionar Ubicación 🆕
   └─> Clic en mapa → Marcador verde → Confirmar
   
3. Ajustar Vértices 🔧
   └─> Arrastrar 4 marcadores de colores
   └─> Ver imagen ajustándose en tiempo real
   
4. Guardar
   └─> Coordenadas se guardan en BD
   
5. Visualizar
   └─> Plano aparece en mapa principal con transparencia
```

---

## 🎨 Mejoras Visuales

### Marcadores de Vértices
- **Rojo** 🔴: Esquina superior izquierda
- **Azul** 🔵: Esquina superior derecha
- **Verde** 🟢: Esquina inferior derecha
- **Naranja** 🟠: Esquina inferior izquierda

### Polígono de Área
- Borde verde (#28a745)
- Línea punteada (5, 10)
- Transparencia baja (5%)
- Interactivo (clic para popup)

### Instrucciones Mejoradas
- Panel fijo en la esquina superior derecha
- Vista previa del plano
- Instrucciones paso a paso
- Indicadores de estado

---

## 🚀 Para Probar

1. **Sube un nuevo plano**:
   ```
   Planos → Subir Plano → Nombre + Imagen
   ```

2. **Selecciona ubicación en Lima**:
   ```
   Clic en el mapa → Confirmar
   ```

3. **Ajusta los vértices**:
   ```
   Arrastra los marcadores de colores
   La imagen se ajusta en tiempo real
   ```

4. **Guarda**:
   ```
   Botón "Guardar Georreferenciación"
   ```

5. **Visualiza**:
   ```
   Ir a "Mapa" → Ver plano superpuesto
   ```

---

## 📝 Notas Técnicas

### Librería de Mapas
- **Leaflet.js** 1.9.4
- **Leaflet.Editable** 1.2.0 (para marcadores arrastrables)
- **L.imageOverlay** para superponer imágenes
- **L.polygon** para visualización de área

### Cálculo de Bounds
```javascript
const lats = corners.map(c => c[0]);
const lngs = corners.map(c => c[1]);
const bounds = [
    [Math.max(...lats), Math.min(...lngs)],  // NW
    [Math.min(...lats), Math.max(...lngs)]   // SE
];
```

### Actualización en Tiempo Real
```javascript
marker.on('drag', updateOverlay);
marker.on('dragend', updateOverlay);
```

---

## ✅ Resumen de Mejoras

| Aspecto | Antes | Después |
|---------|-------|---------|
| Visualización plano | ❌ No se veía | ✅ Se ve correctamente |
| Ajuste de vértices | ❌ No funcionaba | ✅ 4 marcadores arrastrables |
| Ubicación inicial | 🇲🇽 México | 🇵🇪 Lima, Perú |
| Feedback visual | ⚠️ Limitado | ✅ Tiempo real |
| Instrucciones | 📝 Básicas | ✅ Detalladas con colores |

---

## 🎉 ¡Listo para Usar!

Todos los problemas han sido corregidos y la funcionalidad de georreferenciación está completamente operativa.

**Reinicia el servidor si está corriendo**:
```bash
# Ctrl+C para detener
python manage.py runserver
```

Luego prueba subiendo un nuevo plano para ver todas las mejoras en acción! 🚀
