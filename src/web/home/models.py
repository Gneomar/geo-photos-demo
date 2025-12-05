from django.db import models
from django.core.validators import FileExtensionValidator
from PIL import Image
import os


class Photo(models.Model):
    """Modelo para almacenar fotos con metadatos GPS extraídos del EXIF"""
    image = models.ImageField(
        upload_to='photos/%Y/%m/%d/',
        validators=[FileExtensionValidator(['jpg', 'jpeg', 'png'])],
        help_text='Foto con metadatos EXIF GPS'
    )
    thumbnail = models.ImageField(
        upload_to='thumbnails/%Y/%m/%d/',
        blank=True,
        null=True,
        help_text='Miniatura generada automáticamente'
    )
    latitude = models.FloatField(
        null=True,
        blank=True,
        help_text='Latitud extraída del EXIF GPS'
    )
    longitude = models.FloatField(
        null=True,
        blank=True,
        help_text='Longitud extraída del EXIF GPS'
    )
    capture_date = models.DateTimeField(
        null=True,
        blank=True,
        help_text='Fecha de captura de la foto (desde EXIF)'
    )
    uploaded_at = models.DateTimeField(
        auto_now_add=True,
        help_text='Fecha de subida al sistema'
    )
    
    class Meta:
        ordering = ['-uploaded_at']
        verbose_name = 'Foto'
        verbose_name_plural = 'Fotos'
    
    def __str__(self):
        return f'Foto {self.id} - {self.uploaded_at.strftime("%Y-%m-%d %H:%M")}'
    
    def has_gps(self):
        """Verifica si la foto tiene coordenadas GPS"""
        return self.latitude is not None and self.longitude is not None
    
    def save(self, *args, **kwargs):
        """Guardar y generar miniatura automáticamente"""
        super().save(*args, **kwargs)
        
        # Generar miniatura si no existe
        if self.image and not self.thumbnail:
            self.create_thumbnail()
    
    def create_thumbnail(self, size=(200, 200)):
        """Crea una miniatura de la imagen"""
        if not self.image:
            return
        
        try:
            img = Image.open(self.image.path)
            img.thumbnail(size, Image.Resampling.LANCZOS)
            
            # Obtener ruta relativa de la imagen original
            # Por ejemplo: photos/2025/12/03/image.jpg
            image_relative_path = self.image.name
            
            # Crear ruta para thumbnail reemplazando 'photos' por 'thumbnails'
            thumb_relative_path = image_relative_path.replace('photos/', 'thumbnails/')
            
            # Construir ruta absoluta para el thumbnail
            from django.conf import settings
            thumb_full_path = os.path.join(settings.MEDIA_ROOT, thumb_relative_path)
            
            # Crear directorio si no existe
            thumb_dir = os.path.dirname(thumb_full_path)
            os.makedirs(thumb_dir, exist_ok=True)
            
            # Guardar thumbnail
            img.save(thumb_full_path, quality=85)
            
            # Actualizar campo thumbnail con ruta relativa
            self.thumbnail = thumb_relative_path
            Photo.objects.filter(pk=self.pk).update(thumbnail=self.thumbnail)
        except Exception as e:
            print(f"Error creando miniatura: {e}")


class PlanOverlay(models.Model):
    """Modelo para almacenar planos georreferenciados"""
    name = models.CharField(
        max_length=255,
        help_text='Nombre descriptivo del plano'
    )
    image = models.ImageField(
        upload_to='plans/%Y/%m/%d/',
        validators=[FileExtensionValidator(['jpg', 'jpeg', 'png'])],
        help_text='Archivo de imagen del plano'
    )
    
    # Coordenadas de los 4 vértices (corners)
    # Top-left corner
    vertex1_lat = models.FloatField(help_text='Latitud del vértice 1 (superior izquierdo)')
    vertex1_lon = models.FloatField(help_text='Longitud del vértice 1 (superior izquierdo)')
    
    # Top-right corner
    vertex2_lat = models.FloatField(help_text='Latitud del vértice 2 (superior derecho)')
    vertex2_lon = models.FloatField(help_text='Longitud del vértice 2 (superior derecho)')
    
    # Bottom-right corner
    vertex3_lat = models.FloatField(help_text='Latitud del vértice 3 (inferior derecho)')
    vertex3_lon = models.FloatField(help_text='Longitud del vértice 3 (inferior derecho)')
    
    # Bottom-left corner
    vertex4_lat = models.FloatField(help_text='Latitud del vértice 4 (inferior izquierdo)')
    vertex4_lon = models.FloatField(help_text='Longitud del vértice 4 (inferior izquierdo)')
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text='Fecha de creación del registro'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text='Última actualización'
    )
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Plano Georreferenciado'
        verbose_name_plural = 'Planos Georreferenciados'
    
    def __str__(self):
        return f'{self.name} - {self.created_at.strftime("%Y-%m-%d")}'
    
    def get_corners(self):
        """Retorna las coordenadas de los 4 vértices como lista de listas"""
        return [
            [self.vertex1_lat, self.vertex1_lon],  # Top-left
            [self.vertex2_lat, self.vertex2_lon],  # Top-right
            [self.vertex3_lat, self.vertex3_lon],  # Bottom-right
            [self.vertex4_lat, self.vertex4_lon],  # Bottom-left
        ]
