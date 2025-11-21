import jwt
import datetime
from django.conf import settings
from .models import CustomUser 
from django.http import JsonResponse

class s_key:
    def __init__(self, username, user_id): 
        self.username = username
        self.user_id = user_id

    def make_key(self):
        """Создать JWT токен"""
        user = CustomUser.objects.get(id=self.user_id)
        if user.is_superuser:
            role_name = ["admin"]
        elif user.is_staff:
            role_name = ["staff"]
            user_roles = list(user.role.values_list('name', flat=True))
            role_name.extend(user_roles)
        else:
            role_name = ["user"]
            user_roles = list(user.role.values_list('name', flat=True))
            role_name.extend(user_roles)

        payload = {
            "user_id": self.user_id,
            "username": self.username,
            "role": role_name,
            "exp": datetime.datetime.now() + datetime.timedelta(hours=1)
        }
        # Создаём токен
        token = jwt.encode(payload, settings.SECRET, algorithm="HS256")
        return token
    
    @staticmethod
    def check_key(token):
        """Проверка JWT токена"""
        try:
            decoded = jwt.decode(token, settings.SECRET, algorithms=["HS256"])
            return decoded 
        except jwt.ExpiredSignatureError:
            return JsonResponse({'error': 'Токен истёк'}, status=401)
        except jwt.InvalidTokenError:
            return JsonResponse({'error': 'Неверный токен'}, status=401)



def protected_page(request, required_role):
    """Получить JWT токен из cookies и проверить роль. Возвращает JsonResponse с ошибкой или None"""
    try:
        token = request.COOKIES.get('jwt_token')
    except:
        return JsonResponse({'error': 'Нет токена'}, status=401)
    try:
        payload = s_key.check_key(token)
        user_id = payload.get('user_id')
        if not user_id:
            return JsonResponse({'error': 'Неверный токен'}, status=401)
        user_role = payload.get('role')
        if required_role not in user_role and "admin" not in user_role:
            return JsonResponse({'error': 'Недостаточно прав для просмотра страницы'}, status=403)

        request.jwt_payload = payload
        # Доступ разрешён
        return None
    except Exception as e:
        return JsonResponse({'error': 'Неверный токен'}, status=401)
    