# Файл `jump_into_django/acme_project/catalog/urls.py`
from django.urls import path

# Импорт views можно раскомментировать и добавить реальные пути:
# from . import views
from django.urls import path

from . import views

urlpatterns = [
    path('', views.catalog_list),
    path('<int:pk>/', views.catalog_detail),
]

