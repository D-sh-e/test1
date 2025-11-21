from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from main.models import CustomUser, Role
from django.http import JsonResponse
from main.utils import s_key 


    
class UserRoleChangeAPI(APIView):
    """Проверка роли admin"""
    def check_admin(self, token):
        key = s_key.check_key(token)
        if "admin" not in key.get("role", []):
            return Response({'error': 'Неверный токен'}, status=403)  
        return None
    """Обновление списка ролей у пользователя"""
    """Параметры для запроса: token, email, role_list (значения указываются через запятую)"""
    def patch(self, request):
        token= request.query_params.get('token')
        admin_check = self.check_admin(token)
        if admin_check:
            return admin_check
        # email пользователя, которому необходимо изменить роли
        email= request.query_params.get('email')
        # список ролей, в формате: роль1, роль2, роль3
        new_role_str= request.query_params.get('role_list')
        new_role_list = [s.strip() for s in new_role_str.split(',')]
        try:
            user = CustomUser.objects.get(email=email)
        except CustomUser.DoesNotExist:
            return Response({'error': 'Пользователь не найден'}, status=401)  
        user.role.clear()
        for role_name in new_role_list:
            role= Role.objects.get_or_create(name=role_name)[0]
            user.role.add(role)
        user.save()

        return Response({'success'}) 
    
    """Авторизация"""
    """Параметры для запроса: email, password"""
    def post(self, request):
        email = request.query_params.get('email')
        password = request.query_params.get('password')
        try:
            user = CustomUser.objects.get(email=email)
        except CustomUser.DoesNotExist:
            return Response({'error': 'Пользователь не найден'}, status=401)  
        if not user.is_superuser:
            return Response({'error': 'Недостаточно прав у пользователя'}, status=403)  
        if not user.check_password(password):
            return Response({'error': 'Неверный пароль'}, status=401)  
        if not user.is_active:
            return Response({'error': 'Пользователь не найден'}, status=401)  
        # Создать токен
        s_key_obj = s_key(username=email, user_id=user.id)
        token = s_key_obj.make_key()
        return Response({'token': token})




    """Получить информацию о пользователе из БД по email"""
    """Параметры для запроса: token, email пользователя (информацию о котором необходимо получить)"""
    def get(self, request):
        token= request.query_params.get('token')
        admin_check = self.check_admin(token)
        if admin_check:
            return admin_check
        email = request.query_params.get('email')
        try:
            user = CustomUser.objects.get(email=email)
            if user.is_superuser:
                role_name = ["admin"]
            elif user.is_staff:
                role_name = ["staff"]
                user_roles = list(user.role.values_list('name', flat=True))
                role_name.extend(user_roles)
            else:
                role_name = ["user"]
            return Response({
                "email": user.email,
                "first_name": user.first_name,
                "last_name": user.last_name,
                "middle_name": user.middle_name,
                "roles": role_name
            })
        except:
            return Response({'error': "Пользователь " + email + " не существует"}, status=401)
        

