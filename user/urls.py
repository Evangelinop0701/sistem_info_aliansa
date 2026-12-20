from django.urls import path
from . import views
urlpatterns = [
    path('logout/', views.LogoutView, name='logout-user'),
    path('list/', views.user_list, name='user_list'),
    path('reset-password/<int:pk>', views.reset_password, name='reset_password'),
    path('password/change/', views.CustomPasswordChangeView.as_view(), name='password_change'),

     path('dashboard/permissions/', views.PermissionDashboardView.as_view(), name='permission_dashboard'),
    path('assign-role/<int:user_id>/', views.AssignRoleView.as_view(), name='assign_role'),
    path('assign-permission/<int:group_id>/', views.AssignPermissionView.as_view(), name='assign_permission'),

]