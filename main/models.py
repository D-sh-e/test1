from django.contrib.auth.models import AbstractUser, UserManager
from django.db import models
from django.db import models
import bcrypt
from django.contrib.auth.models import Permission

class CustomUserManager(models.Manager):
    def get_by_natural_key(self, username):
        return self.get(**{self.model.USERNAME_FIELD: username})
    
    def normalize_email(self, email):
        """email к нижнему регистру"""
        if not email or '@' not in email:
            raise ValueError('Некорректный email адрес')
        local_part, domain = email.split('@', 1)
        return f"{local_part}@{domain.lower()}"
    
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('Не заполнен Email')
        if not password:
            raise ValueError('Не заполнен пароль')
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(email, password, **extra_fields)







class Role(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name='Название роли')
    permissions = models.ManyToManyField(Permission, blank=True, verbose_name='Права')
    
    class Meta:
        verbose_name = 'Роль'
        verbose_name_plural = 'Роли'
    
    def __str__(self):
        return self.name

class CustomUser(models.Model):
    email = models.EmailField(unique=True, verbose_name='Email')
    first_name = models.CharField(max_length=150, blank=True, verbose_name='ИМЯ')
    last_name = models.CharField(max_length=150, blank=True, verbose_name='ФАМИЛИЯ')
    middle_name = models.CharField(max_length=150, blank=True, verbose_name='ОТЧЕСТВО')
    password = models.CharField(max_length=128, verbose_name='Пароль')
    is_staff = models.BooleanField(default=False, verbose_name='Персонал')
    is_superuser = models.BooleanField(default=False, verbose_name='Суперпользователь')
    is_active = models.BooleanField(default=True, verbose_name='Активен')
    
    role = models.ManyToManyField(
        Role,
        null=True,
        blank=True,
        verbose_name='Роль',
    )
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []
    db_table = 'users'
    
    objects = CustomUserManager()
    
    @property
    def is_anonymous(self):
        return False
    
    @property
    def is_authenticated(self):
        return True




    def set_password(self, raw_password):
        self.password = bcrypt.hashpw(raw_password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    
    def check_password(self, raw_password):
        return bcrypt.checkpw(raw_password.encode('utf-8'), self.password.encode('utf-8'))
    
    def has_perm(self, permission, obj=None):
        if self.is_superuser:
            return True
        user_roles = self.role.all()
        if user_roles:
            app_label = permission.split('.')[0]
            codename = permission.split('.')[-1]
            for role in user_roles:
                if role.permissions.filter(
                    content_type__app_label=app_label,
                    codename=codename
                ).exists():
                    return True
        return False
    
    def has_module_perms(self, app_label):
        if self.is_superuser:
            return True
        user_roles = self.role.all()
        if user_roles:
            for role in user_roles:
                if role.permissions.filter(content_type__app_label=app_label).exists():
                    return True
        return False
    
    def save(self, *args, **kwargs):
        """Автоматически назначить роль user всем пользователям"""
        super().save(*args, **kwargs)
        user_role = Role.objects.get_or_create(name='user')[0]
        self.role.add(user_role)
        
    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'




    