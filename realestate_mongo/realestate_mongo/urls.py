from django.contrib import admin
from django.urls import path
from properties_mongo import views

urlpatterns = [
    path("", views.property_list, name="property_list_mongo"),
    path("property/<id>/", views.property_detail, name="property_detail_mongo"),
    path("agent/<id>/", views.agent_detail, name="agent_detail_mongo"),
]
