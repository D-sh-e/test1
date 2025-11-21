from django.contrib import admin
from .models import CustomUser, Role  # Импортируйте Role, если нужно
from .forms import  CustomUserChangeForm  # Импортируйте формы

class CustomUserAdmin(admin.ModelAdmin):
    form = CustomUserChangeForm
    list_display = ('email', 'first_name', 'last_name', 'middle_name', 'is_staff', 'is_active')
    list_filter = ('is_staff', 'is_active', 'role')
    search_fields = ('email', 'first_name', 'last_name', 'middle_name')
    ordering = ('email',)
    filter_horizontal = ('role',)
    # Группировка полей
    fieldsets = (
        (None, {'fields': ('email',)}),
        ('Персональная информация', {'fields': ('first_name', 'last_name', 'middle_name', 'role')}),
        ('Разрешения', {'fields': ('is_active', 'is_staff', 'is_superuser')}),
    )

    def has_add_permission(self, request):
        return False


admin.site.register(CustomUser, CustomUserAdmin)


@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ('name',)
    filter_horizontal = ('permissions',)
