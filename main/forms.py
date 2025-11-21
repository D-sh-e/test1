from django import forms
from .models import CustomUser


class CustomUserChangeForm(forms.ModelForm):
    """Форма для изменения пользователя"""
    class Meta:
        model = CustomUser
        fields = ('email', 'first_name', 'last_name', 'middle_name', 'role', 'is_staff', 'is_superuser', 'is_active', 'password')
        exclude = ['password']
