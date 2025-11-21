from django.shortcuts import render
from main.utils import s_key
from main.utils import protected_page
from main.models import CustomUser
from django.http import JsonResponse
from django.shortcuts import redirect





def registration(request):
    """Отображение страницы регистрации"""
    token = request.COOKIES.get('jwt_token')
    if token:
        return redirect('/edit_profile/') 
    return render(request, 'main/registration.html')

def registration_create(request):
    """Регистрация пользователя"""
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        password_repeat = request.POST.get('password_repeat')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        middle_name = request.POST.get('middle_name')

        if password != password_repeat:
            return JsonResponse({'error': 'Пароли несовпадают'}, status=401) 

        if CustomUser.objects.filter(email=email).exists():
            return JsonResponse({'error': 'Пользователь уже существует'}, status=401)
        
        user = CustomUser.objects.create_user(
                email=email,
                first_name=first_name,
                last_name=last_name,
                middle_name=middle_name,
                password=password
            )

        # Создать токен
        s_key_obj = s_key(username=email, user_id=user.id)
        token = s_key_obj.make_key()
        return JsonResponse({'token': token})

def login(request):
    """Отображение страницы логина"""
    token = request.COOKIES.get('jwt_token')
    if token:
        return redirect('/edit_profile/') 
    return render(request, 'main/login.html')

def login_check(request):
    """Авторизация"""
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        try:
            user = CustomUser.objects.get(email=email)
        except CustomUser.DoesNotExist:
            return JsonResponse({'error': 'Пользователь не найден'}, status=401)
        if not user.check_password(password):
            return JsonResponse({'error': 'Неверный пароль'}, status=401)
        if not user.is_active:
            return JsonResponse({'error': 'Пользователь не найден'}, status=401)
        # Создать токен
        s_key_obj = s_key(username=email, user_id=user.id)
        token = s_key_obj.make_key()
        return JsonResponse({'token': token})




def edit_profile(request):
    """Отображение страницы редактирования данных пользователя"""
    error_response = protected_page(request, required_role='user')  
    if error_response:
        return redirect('/login/')
    user = CustomUser.objects.get(email=request.jwt_payload["username"])
    context = {
        'user' : user,
    }
    return render(request, 'main/edit_profile.html', context)

def edit_profile_DB(request):
    """Обновление данных пользователя в БД"""
    if request.method == 'POST':
        protected_page(request, required_role='user')

        email = request.POST.get('email')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        middle_name = request.POST.get('middle_name')
        password = request.POST.get('password')
        password_repeat = request.POST.get('password_repeat')
        if password != None and password != password_repeat:
            return JsonResponse({'error': 'Пароли несовпадают'}, status=401) 

        user = CustomUser.objects.get(email=request.jwt_payload["username"])
        user.email = email
        user.first_name = first_name
        user.last_name = last_name
        user.middle_name = middle_name
        if password != None:
            user.set_password(password) 

        user.save()
        response = JsonResponse({'status':'success'})

        # Удалить текущий токен
        response.delete_cookie('jwt_token')

        # Создать новый токен
        s_key_obj = s_key(username=email, user_id=user.id)
        token = s_key_obj.make_key()
        return JsonResponse({'token': token})


def page1(request):
    """Отображение страницы 1"""
    error_response = protected_page(request, required_role='page1') 
    if error_response:
        return redirect('/edit_profile/')
    return render(request, 'main/page1.html')


def page2(request):
    """Отображение страницы 2"""
    error_response = protected_page(request, required_role='page2') 
    if error_response:
        return redirect('/edit_profile/')
    return render(request, 'main/page2.html')



def delete_account(request):
    """Удаление аккаунта"""
    protected_page(request, required_role='user')
    user = CustomUser.objects.get(email=request.jwt_payload["username"])
    user.is_active = False
    user.save()
    response = redirect('/login/') 
    response.delete_cookie('jwt_token')
    return response