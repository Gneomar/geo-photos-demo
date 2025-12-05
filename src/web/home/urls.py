from django.urls import path
from . import views

urlpatterns = [
    # Vista principal
    path('', views.index, name='index'),
    
    # Fotos
    path('photos/', views.PhotoListView.as_view(), name='photo_list'),
    path('photos/<int:pk>/', views.PhotoDetailView.as_view(), name='photo_detail'),
    path('photos/upload/', views.upload_photo, name='upload_photo'),
    path('photos/upload-multiple/', views.upload_multiple_photos, name='upload_multiple_photos'),
    path('gallery/', views.photo_gallery, name='photo_gallery'),
    
    # Mapa
    path('map/', views.map_view, name='map'),
    
    # Planos
    path('plans/', views.PlanListView.as_view(), name='plan_list'),
    path('plans/upload/', views.upload_plan, name='upload_plan'),
    path('plans/<int:pk>/select-location/', views.select_plan_location, name='select_plan_location'),
    path('plans/<int:pk>/georeference/', views.georeference_plan, name='georeference_plan'),
    path('plans/save-coordinates/', views.save_plan_coordinates, name='save_plan_coordinates'),
    
    # API
    path('api/photos/geojson/', views.api_photos_geojson, name='api_photos_geojson'),
]
