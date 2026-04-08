from django.urls import path
from . import views

app_name = 'projects'

urlpatterns = [
    path('', views.portfolio_index, name='portfolio_index'),
    path('project/<int:pk>/', views.project_detail, name='project_detail'),
]
