from django.urls import path
from .views import athletes_list, add_athlete


urlpatterns = [
    path('', athletes_list, name='athletes_list'),
    path('add/', add_athlete, name='add_athlete'),
    path('add/', add_athlete, name='add_athlete'),

]
