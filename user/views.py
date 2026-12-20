from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.hashers import make_password
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin, UserPassesTestMixin
from django.contrib.auth.views import PasswordChangeView
from django.urls import reverse_lazy
from .form import CustomPasswordChangeForm
from django.contrib.auth.models import User, Group, Permission
from django.views.generic import TemplateView, View
import json

# Create your views here.
@login_required
def LogoutView(request):
    logout(request)
    return redirect('login')

@login_required
def user_list(request):
    obj = User.objects.all()
    user = []
    for i in obj:
        for g in i.groups.all():
            user.append({
                'id':i.pk,
                'name': f"{i.first_name} {i.last_name}",
                'username': i.username,
                'group': g.name
            })
    context = {
        'title':'User List',
        'data': user
    }

    return render(request, 'user_list.html', context)

@login_required
def reset_password(request,pk):
        userData = get_object_or_404(User,pk=int(pk))
        password = make_password('password123')
        userData.password=password
        userData.save()
        update_session_auth_hash(request, userData)
        messages.success(request, f'Password ba {userData.first_name} {userData.last_name} Reset ho Susesu!')
        return redirect('permission_dashboard')

class CustomPasswordChangeView(LoginRequiredMixin, PasswordChangeView):
    template_name = 'password_change.html'
    form_class = CustomPasswordChangeForm
    success_url = reverse_lazy('home')
    
    def form_valid(self, form):
        response = super().form_valid(form)
        # Keep the user logged in after password change
        update_session_auth_hash(self.request, form.user)
        return response
    
    def form_invalid(self, form):
        return self.render_to_response(self.get_context_data(form=form))
    

class AdminRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return (
            self.request.user.is_superuser or
            self.request.user.groups.filter(name='admin').exists()
        )

    def handle_no_permission(self):
        return render(self.request, 'auth/404.html', status=404)


class PermissionDashboardView(LoginRequiredMixin, AdminRequiredMixin, TemplateView):
    template_name = 'user_list.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        users = User.objects.all()
        groups = Group.objects.all()
        permissions = Permission.objects.all()

        # mapping group -> permission ids
        group_permissions = {}
        for g in groups:
            group_permissions[g.id] = list(
                g.permissions.values_list('id', flat=True)
            )

        context.update({
            'users': users,
            'groups': groups,
            'permissions': permissions,
            'group_permissions_json': json.dumps(group_permissions),
            'title': 'Permission Dashboard'
        })

        return context

# 👤 Assign Role to User
class AssignRoleView(LoginRequiredMixin, AdminRequiredMixin, View):
    def post(self, request, user_id):
        user = get_object_or_404(User, id=user_id)
        group_id = request.POST.get('group')
        group = Group.objects.get(id=group_id)

        user.groups.clear()
        user.groups.add(group)
        messages.success(request, f'User Role Muda ba {group.name} ona!')
        return redirect('permission_dashboard')


# 🔑 Assign Permissions to Group
class AssignPermissionView(LoginRequiredMixin, AdminRequiredMixin, View):
    def post(self, request, group_id):
        group = get_object_or_404(Group, id=group_id)
        perm_ids = request.POST.getlist('permissions')

        group.permissions.set(perm_ids)

        return redirect('permission_dashboard')