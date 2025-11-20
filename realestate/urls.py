from django.contrib import admin
from django.urls import path
from properties import views  # ojo: importamos views de la app

urlpatterns = [
    path("admin/", admin.site.urls),

    # Vistas basadas en funciones
    path("", views.property_list, name="property_list"),
    path("property/<int:id>/", views.property_detail, name="property_detail"),
    path("agent/<int:id>/", views.agent_detail, name="agent_detail"),
    path("property/new/", views.create_property, name="create_property"),

    # 👇 Vistas genéricas
    path("generic/", views.PropertyListView.as_view(), name="property_list_generic"),
    path("generic/<int:pk>/", views.PropertyDetailView.as_view(), name="property_detail_generic"),
]

handler404 = "properties.views.custom_404"
