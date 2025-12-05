from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.generic import ListView, DetailView
from .models import Photo, PlanOverlay
from .utils import extract_photo_metadata
import json


# ==================== VISTAS PRINCIPALES ====================

def index(request):
    """Vista principal - Dashboard"""
    photos_count = Photo.objects.count()
    photos_with_gps = Photo.objects.filter(
        latitude__isnull=False,
        longitude__isnull=False
    ).count()
    plans_count = PlanOverlay.objects.count()
    
    recent_photos = Photo.objects.all()[:6]
    
    context = {
        'photos_count': photos_count,
        'photos_with_gps': photos_with_gps,
        'plans_count': plans_count,
        'recent_photos': recent_photos,
    }
    return render(request, 'home/index.html', context)


# ==================== VISTAS DE FOTOS ====================

class PhotoListView(ListView):
    """Lista todas las fotos"""
    model = Photo
    template_name = 'home/photo_list.html'
    context_object_name = 'photos'
    paginate_by = 12


class PhotoDetailView(DetailView):
    """Detalle de una foto específica"""
    model = Photo
    template_name = 'home/photo_detail.html'
    context_object_name = 'photo'


def upload_multiple_photos(request):
    """Vista para subir múltiples fotos a la vez"""
    if request.method == 'POST':
        files = request.FILES.getlist('photos')
        
        if not files:
            messages.error(request, 'No se seleccionaron archivos')
            return redirect('upload_multiple_photos')
        
        # Contadores para resultados
        success_count = 0
        error_count = 0
        no_gps_count = 0
        errors = []
        
        for photo_file in files:
            # Validar extensión
            allowed_extensions = ['jpg', 'jpeg', 'png']
            ext = photo_file.name.split('.')[-1].lower()
            
            if ext not in allowed_extensions:
                error_count += 1
                errors.append(f'{photo_file.name}: Formato no permitido (solo JPG, JPEG, PNG)')
                continue
            
            try:
                # Crear objeto Photo
                photo = Photo(image=photo_file)
                photo.save()
                
                # Extraer metadatos
                image_path = photo.image.path
                metadata = extract_photo_metadata(image_path)
                
                if metadata['latitude'] and metadata['longitude']:
                    photo.latitude = metadata['latitude']
                    photo.longitude = metadata['longitude']
                else:
                    no_gps_count += 1
                
                if metadata['capture_date']:
                    photo.capture_date = metadata['capture_date']
                
                photo.save()
                
                # Generar thumbnail
                photo.create_thumbnail()
                
                success_count += 1
                
            except Exception as e:
                error_count += 1
                errors.append(f'{photo_file.name}: {str(e)}')
        
        # Mostrar resultados
        if success_count > 0:
            msg = f'✅ {success_count} foto(s) subida(s) correctamente'
            if no_gps_count > 0:
                msg += f'. ⚠️ {no_gps_count} sin GPS'
            messages.success(request, msg)
        
        if error_count > 0:
            messages.error(request, f'❌ {error_count} foto(s) con errores')
            for error in errors[:5]:  # Mostrar máximo 5 errores
                messages.warning(request, error)
        
        return redirect('photo_list')
    
    return render(request, 'home/upload_photos_multiple.html')


def upload_photo(request):
    """Vista para subir una foto"""
    if request.method == 'POST':
        if 'photo' not in request.FILES:
            messages.error(request, 'No se seleccionó ninguna foto')
            return redirect('upload_photo')
        
        photo_file = request.FILES['photo']
        
        # Validar extensión
        allowed_extensions = ['jpg', 'jpeg', 'png']
        ext = photo_file.name.split('.')[-1].lower()
        if ext not in allowed_extensions:
            messages.error(request, 'Solo se permiten archivos JPG, JPEG o PNG')
            return redirect('upload_photo')
        
        # Crear objeto Photo
        photo = Photo(image=photo_file)
        photo.save()
        
        # Extraer metadatos EXIF
        try:
            metadata = extract_photo_metadata(photo.image.path)
            photo.latitude = metadata['latitude']
            photo.longitude = metadata['longitude']
            photo.capture_date = metadata['capture_date']
            photo.save()
            
            if photo.has_gps():
                messages.success(
                    request,
                    f'Foto subida correctamente con GPS: ({photo.latitude:.6f}, {photo.longitude:.6f})'
                )
            else:
                messages.warning(
                    request,
                    '⚠️ Foto subida pero no contiene metadatos GPS en EXIF'
                )
        except Exception as e:
            messages.warning(
                request,
                f'Foto subida pero hubo error al extraer metadatos: {str(e)}'
            )
        
        return redirect('photo_detail', pk=photo.pk)
    
    return render(request, 'home/upload_photo.html')


def photo_gallery(request):
    """Galería de fotos"""
    photos = Photo.objects.all()
    return render(request, 'home/photo_gallery.html', {'photos': photos})


# ==================== VISTAS DE MAPA ====================

def map_view(request):
    """Vista principal del mapa con todas las fotos y planos"""
    photos = Photo.objects.filter(
        latitude__isnull=False,
        longitude__isnull=False
    )
    plans = PlanOverlay.objects.all()
    
    # Preparar datos para JavaScript
    photos_data = []
    for photo in photos:
        photos_data.append({
            'id': photo.id,
            'lat': photo.latitude,
            'lon': photo.longitude,
            'image_url': photo.image.url,
            'thumbnail_url': photo.thumbnail.url if photo.thumbnail else photo.image.url,
            'capture_date': photo.capture_date.strftime('%Y-%m-%d %H:%M') if photo.capture_date else 'N/A',
        })
    
    plans_data = []
    for plan in plans:
        plans_data.append({
            'id': plan.id,
            'name': plan.name,
            'image_url': plan.image.url,
            'corners': plan.get_corners(),
        })
    
    context = {
        'photos_json': json.dumps(photos_data),
        'plans_json': json.dumps(plans_data),
    }
    
    return render(request, 'home/map.html', context)


# ==================== VISTAS DE PLANOS ====================

class PlanListView(ListView):
    """Lista todos los planos georreferenciados"""
    model = PlanOverlay
    template_name = 'home/plan_list.html'
    context_object_name = 'plans'


def upload_plan(request):
    """Vista para subir un plano"""
    if request.method == 'POST':
        name = request.POST.get('name')
        
        if not name:
            messages.error(request, 'Debe proporcionar un nombre para el plano')
            return redirect('upload_plan')
        
        if 'plan_image' not in request.FILES:
            messages.error(request, 'No se seleccionó ninguna imagen')
            return redirect('upload_plan')
        
        plan_file = request.FILES['plan_image']
        
        # Validar extensión
        allowed_extensions = ['jpg', 'jpeg', 'png']
        ext = plan_file.name.split('.')[-1].lower()
        if ext not in allowed_extensions:
            messages.error(request, 'Solo se permiten archivos JPG, JPEG o PNG')
            return redirect('upload_plan')
        
        # Crear objeto temporal con coordenadas por defecto (Lima, Perú)
        # El usuario las ajustará en la vista de selección de ubicación
        plan = PlanOverlay(
            name=name,
            image=plan_file,
            # Coordenadas iniciales (Lima, Perú - se ajustarán luego)
            vertex1_lat=-12.04, vertex1_lon=-77.05,
            vertex2_lat=-12.04, vertex2_lon=-77.04,
            vertex3_lat=-12.05, vertex3_lon=-77.04,
            vertex4_lat=-12.05, vertex4_lon=-77.05,
        )
        plan.save()
        
        messages.success(request, 'Plano subido. Ahora selecciona la ubicación preliminar en el mapa.')
        return redirect('select_plan_location', pk=plan.pk)
    
    return render(request, 'home/upload_plan.html')


def select_plan_location(request, pk):
    """Vista para seleccionar ubicación preliminar del plano en el mapa"""
    plan = get_object_or_404(PlanOverlay, pk=pk)
    
    if request.method == 'POST':
        # Obtener coordenadas del punto seleccionado
        data = json.loads(request.body)
        center_lat = data.get('lat')
        center_lon = data.get('lon')
        
        if center_lat and center_lon:
            # Calcular coordenadas de los 4 vértices alrededor del punto central
            # Crear un cuadrado de aproximadamente 100m x 100m
            offset = 0.0005  # Aproximadamente 50-60 metros
            
            plan.vertex1_lat = center_lat + offset
            plan.vertex1_lon = center_lon - offset
            plan.vertex2_lat = center_lat + offset
            plan.vertex2_lon = center_lon + offset
            plan.vertex3_lat = center_lat - offset
            plan.vertex3_lon = center_lon + offset
            plan.vertex4_lat = center_lat - offset
            plan.vertex4_lon = center_lon - offset
            plan.save()
            
            return JsonResponse({
                'success': True,
                'redirect_url': f'/plans/{plan.pk}/georeference/'
            })
        
        return JsonResponse({'success': False, 'error': 'Coordenadas inválidas'}, status=400)
    
    context = {
        'plan': plan,
    }
    return render(request, 'home/select_plan_location.html', context)


def georeference_plan(request, pk):
    """Vista para georreferenciar un plano (ajustar vértices)"""
    plan = get_object_or_404(PlanOverlay, pk=pk)
    
    context = {
        'plan': plan,
        'plan_json': json.dumps({
            'id': plan.id,
            'name': plan.name,
            'image_url': plan.image.url,
            'corners': plan.get_corners(),
        })
    }
    
    return render(request, 'home/georeference_plan.html', context)


@require_POST
def save_plan_coordinates(request):
    """API para guardar las coordenadas del plano georreferenciado"""
    try:
        data = json.loads(request.body)
        plan_id = data.get('plan_id')
        corners = data.get('corners')
        
        if not plan_id or not corners or len(corners) != 4:
            return JsonResponse({
                'success': False,
                'error': 'Datos inválidos'
            }, status=400)
        
        plan = get_object_or_404(PlanOverlay, pk=plan_id)
        
        # Actualizar coordenadas
        plan.vertex1_lat = corners[0][0]
        plan.vertex1_lon = corners[0][1]
        plan.vertex2_lat = corners[1][0]
        plan.vertex2_lon = corners[1][1]
        plan.vertex3_lat = corners[2][0]
        plan.vertex3_lon = corners[2][1]
        plan.vertex4_lat = corners[3][0]
        plan.vertex4_lon = corners[3][1]
        plan.save()
        
        return JsonResponse({
            'success': True,
            'message': 'Georreferenciación guardada correctamente'
        })
    
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=500)


# ==================== API ENDPOINTS ====================

def api_photos_geojson(request):
    """API que retorna todas las fotos en formato GeoJSON"""
    photos = Photo.objects.filter(
        latitude__isnull=False,
        longitude__isnull=False
    )
    
    features = []
    for photo in photos:
        features.append({
            'type': 'Feature',
            'geometry': {
                'type': 'Point',
                'coordinates': [photo.longitude, photo.latitude]
            },
            'properties': {
                'id': photo.id,
                'image_url': photo.image.url,
                'thumbnail_url': photo.thumbnail.url if photo.thumbnail else photo.image.url,
                'capture_date': photo.capture_date.isoformat() if photo.capture_date else None,
                'uploaded_at': photo.uploaded_at.isoformat(),
            }
        })
    
    geojson = {
        'type': 'FeatureCollection',
        'features': features
    }
    
    return JsonResponse(geojson)
