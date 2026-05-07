from django.urls import path
from .views import pro, pro2, pro3

urlpatterns = [
    path('pro/', pro),
    path('pro2', pro2),
    path('pro3/', pro3)
]