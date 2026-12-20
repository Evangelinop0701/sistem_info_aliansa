from django.urls import path
from . import views

urlpatterns = [
    # ================= URL bq munisipiu =======================
    path('mun-list/', views.mun_list, name='mun_list'),
    path('add-mun/', views.add_mun, name='add_mun'),
    path('edit-mun/<str:hashed>/', views.edit_mun, name='edit_mun'),
    path('delete-mun/<str:hashed>/', views.delete_mun, name='delete_mun'),
]