from django.urls import path
from . import views

urlpatterns = [
    path("", views.property_list, name="property_list"),
    path("create/", views.property_create, name="property_create"),
    path("<int:pk>/", views.property_detail, name="property_detail"),
    path("<int:pk>/update/", views.property_update, name="property_update"),
    path("<int:pk>/delete/", views.property_delete, name="property_delete"),
    
    # === Favorites ===
    path("favorites/", views.list_favorites, name="list_favorites"),
    path("favorites/add/<int:property_id>/", views.add_favorite, name="add_favorite"),
    path("favorites/remove/<int:property_id>/", views.remove_favorite, name="remove_favorite"),
]
