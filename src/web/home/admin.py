from django.contrib import admin
from .models import Photo, PlanOverlay


@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    list_display = ('id', 'image_thumbnail', 'latitude', 'longitude', 'has_gps', 'capture_date', 'uploaded_at')
    list_filter = ('uploaded_at', 'capture_date')
    search_fields = ('id',)
    readonly_fields = ('uploaded_at', 'thumbnail_preview')
    
    fieldsets = (
        ('Imagen', {
            'fields': ('image', 'thumbnail_preview')
        }),
        ('Coordenadas GPS', {
            'fields': ('latitude', 'longitude')
        }),
        ('Fechas', {
            'fields': ('capture_date', 'uploaded_at')
        }),
    )
    
    def image_thumbnail(self, obj):
        if obj.thumbnail:
            return f'<img src="{obj.thumbnail.url}" width="50" height="50" />'
        return '-'
    image_thumbnail.short_description = 'Vista previa'
    image_thumbnail.allow_tags = True
    
    def thumbnail_preview(self, obj):
        if obj.image:
            return f'<img src="{obj.image.url}" style="max-width: 300px; max-height: 300px;" />'
        return '-'
    thumbnail_preview.short_description = 'Imagen completa'
    thumbnail_preview.allow_tags = True


@admin.register(PlanOverlay)
class PlanOverlayAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'image_thumbnail', 'created_at', 'updated_at')
    list_filter = ('created_at', 'updated_at')
    search_fields = ('name',)
    readonly_fields = ('created_at', 'updated_at', 'image_preview')
    
    fieldsets = (
        ('Información básica', {
            'fields': ('name', 'image', 'image_preview')
        }),
        ('Vértice 1 (Superior Izquierdo)', {
            'fields': ('vertex1_lat', 'vertex1_lon')
        }),
        ('Vértice 2 (Superior Derecho)', {
            'fields': ('vertex2_lat', 'vertex2_lon')
        }),
        ('Vértice 3 (Inferior Derecho)', {
            'fields': ('vertex3_lat', 'vertex3_lon')
        }),
        ('Vértice 4 (Inferior Izquierdo)', {
            'fields': ('vertex4_lat', 'vertex4_lon')
        }),
        ('Fechas', {
            'fields': ('created_at', 'updated_at')
        }),
    )
    
    def image_thumbnail(self, obj):
        if obj.image:
            return f'<img src="{obj.image.url}" width="50" height="50" />'
        return '-'
    image_thumbnail.short_description = 'Vista previa'
    image_thumbnail.allow_tags = True
    
    def image_preview(self, obj):
        if obj.image:
            return f'<img src="{obj.image.url}" style="max-width: 400px; max-height: 400px;" />'
        return '-'
    image_preview.short_description = 'Plano completo'
    image_preview.allow_tags = True
