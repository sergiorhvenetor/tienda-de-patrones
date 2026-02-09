from django.urls import path
from . import views

app_name = 'patterns'

urlpatterns = [
    path('', views.pattern_list, name='pattern_list'),
    path('<slug:category_slug>/', views.pattern_list,
         name='pattern_list_by_category'),
    path('<int:id>/<slug:slug>/', views.pattern_detail,
         name='pattern_detail'),
]
