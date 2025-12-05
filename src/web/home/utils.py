"""
Utilidades para extraer metadatos EXIF de imágenes
"""
import exifread
from datetime import datetime
from django.utils import timezone
from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS


def convert_to_degrees(value):
    """
    Convierte coordenadas GPS de formato EXIF a grados decimales
    
    Args:
        value: Valor en formato EXIF (grados, minutos, segundos)
    
    Returns:
        float: Coordenada en grados decimales
    """
    d = float(value.values[0].num) / float(value.values[0].den)
    m = float(value.values[1].num) / float(value.values[1].den)
    s = float(value.values[2].num) / float(value.values[2].den)
    
    return d + (m / 60.0) + (s / 3600.0)


def get_gps_coordinates_pillow(image_path):
    """
    Extrae coordenadas GPS de una imagen usando Pillow
    
    Args:
        image_path: Ruta al archivo de imagen
    
    Returns:
        tuple: (latitude, longitude) o (None, None) si no hay GPS
    """
    try:
        image = Image.open(image_path)
        exifdata = image.getexif()
        
        if not exifdata:
            return None, None
        
        # Buscar información GPS
        gps_info = {}
        for tag_id, value in exifdata.items():
            tag = TAGS.get(tag_id, tag_id)
            if tag == 'GPSInfo':
                for gps_tag_id in value:
                    gps_tag = GPSTAGS.get(gps_tag_id, gps_tag_id)
                    gps_info[gps_tag] = value[gps_tag_id]
        
        if not gps_info:
            return None, None
        
        # Extraer latitud
        lat = None
        lon = None
        
        if 'GPSLatitude' in gps_info and 'GPSLatitudeRef' in gps_info:
            lat_data = gps_info['GPSLatitude']
            lat_ref = gps_info['GPSLatitudeRef']
            # Manejar diferentes formatos (tupla o valores directos)
            if hasattr(lat_data, '__iter__') and not isinstance(lat_data, (str, bytes)):
                try:
                    lat = float(lat_data[0]) + float(lat_data[1]) / 60.0 + float(lat_data[2]) / 3600.0
                except (TypeError, IndexError):
                    lat = float(lat_data[0]) if len(lat_data) > 0 else None
            else:
                lat = float(lat_data)
            
            if lat and lat_ref == 'S':
                lat = -lat
        
        # Extraer longitud
        if 'GPSLongitude' in gps_info and 'GPSLongitudeRef' in gps_info:
            lon_data = gps_info['GPSLongitude']
            lon_ref = gps_info['GPSLongitudeRef']
            # Manejar diferentes formatos (tupla o valores directos)
            if hasattr(lon_data, '__iter__') and not isinstance(lon_data, (str, bytes)):
                try:
                    lon = float(lon_data[0]) + float(lon_data[1]) / 60.0 + float(lon_data[2]) / 3600.0
                except (TypeError, IndexError):
                    lon = float(lon_data[0]) if len(lon_data) > 0 else None
            else:
                lon = float(lon_data)
            
            if lon and lon_ref == 'W':
                lon = -lon
        
        return lat, lon
    
    except Exception as e:
        print(f"Error extrayendo GPS con Pillow: {e}")
        return None, None


def get_gps_coordinates_exifread(image_path):
    """
    Extrae coordenadas GPS de una imagen usando exifread (método alternativo)
    
    Args:
        image_path: Ruta al archivo de imagen
    
    Returns:
        tuple: (latitude, longitude) o (None, None) si no hay GPS
    """
    try:
        with open(image_path, 'rb') as f:
            tags = exifread.process_file(f, details=False)
        
        if 'GPS GPSLatitude' not in tags or 'GPS GPSLongitude' not in tags:
            return None, None
        
        lat = convert_to_degrees(tags['GPS GPSLatitude'])
        lon = convert_to_degrees(tags['GPS GPSLongitude'])
        
        # Ajustar signo según referencia
        if tags.get('GPS GPSLatitudeRef'):
            if str(tags['GPS GPSLatitudeRef']) == 'S':
                lat = -lat
        
        if tags.get('GPS GPSLongitudeRef'):
            if str(tags['GPS GPSLongitudeRef']) == 'W':
                lon = -lon
        
        return lat, lon
    
    except Exception as e:
        print(f"Error extrayendo GPS con exifread: {e}")
        return None, None


def get_exif_date(image_path):
    """
    Extrae la fecha de captura de una imagen desde EXIF
    
    Args:
        image_path: Ruta al archivo de imagen
    
    Returns:
        datetime o None: Fecha de captura si existe
    """
    try:
        image = Image.open(image_path)
        exifdata = image.getexif()
        
        if not exifdata:
            return None
        
        # Buscar fecha de captura
        for tag_id, value in exifdata.items():
            tag = TAGS.get(tag_id, tag_id)
            if tag in ['DateTime', 'DateTimeOriginal', 'DateTimeDigitized']:
                try:
                    # Formato típico: '2024:03:15 10:30:45'
                    date_str = str(value)
                    naive_dt = datetime.strptime(date_str, '%Y:%m:%d %H:%M:%S')
                    # Convertir a timezone-aware
                    return timezone.make_aware(naive_dt)
                except:
                    pass
        
        return None
    
    except Exception as e:
        print(f"Error extrayendo fecha EXIF: {e}")
        return None


def extract_photo_metadata(image_path):
    """
    Extrae todos los metadatos relevantes de una foto
    
    Args:
        image_path: Ruta al archivo de imagen
    
    Returns:
        dict: Diccionario con latitude, longitude y capture_date
    """
    # Intentar primero con Pillow
    lat, lon = get_gps_coordinates_pillow(image_path)
    
    # Si falla, intentar con exifread
    if lat is None or lon is None:
        lat, lon = get_gps_coordinates_exifread(image_path)
    
    # Extraer fecha
    capture_date = get_exif_date(image_path)
    
    return {
        'latitude': lat,
        'longitude': lon,
        'capture_date': capture_date,
    }
