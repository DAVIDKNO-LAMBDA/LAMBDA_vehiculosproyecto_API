from datetime import timedelta
from django.db import models
from django.utils import timezone
from django.utils.crypto import get_random_string
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin, Group



class UserManager(BaseUserManager):
    def create_user(self, correo, nombres, apellidos, password=None, **extra_fields):
        if not correo:
            raise ValueError('El usuario debe tener un correo electrónico.')
        if not nombres:
            raise ValueError('El usuario debe tener un un nombre.')
        if not apellidos:
            raise ValueError('El usuario debe tener un apellido.')

        correo = self.normalize_email(correo)
        user = self.model(
            correo=correo,
            nombres=nombres,
            apellidos=apellidos,
            **extra_fields
        )

        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, correo, nombres, apellidos, password=None, **extra_fields):
        extra_fields.setdefault('is_admin', True)
        extra_fields.setdefault('is_superuser', True)

        if extra_fields.get('is_admin') is not True:
            raise ValueError('El superusuario debe tener is_admin=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('El superusuario debe tener is_superuser=True.')

        return self.create_user(correo, nombres, apellidos, password, **extra_fields)
    



class Usuario(AbstractBaseUser, PermissionsMixin):
    correo = models.EmailField(verbose_name='Correo', max_length=255, unique=True)
    nombres = models.CharField(max_length=30, verbose_name='Nombres')
    apellidos = models.CharField(max_length=30, verbose_name='Apellidos')
    activo = models.BooleanField(default=True)
    es_admin = models.BooleanField(default=False)
    created_at = models.DateTimeField(default=timezone.now, db_index=True)
    updated_at = models.DateTimeField(default=timezone.now, db_index=True)

    rol = models.ForeignKey(
        Group, related_name="usuarios", on_delete=models.SET_NULL,
        null=True, blank=True, verbose_name='Rol'
    )

    # Token para recuperación de contraseña
    reset_password_token = models.CharField(max_length=200, blank=True, null=True)
    reset_password_token_expires_at = models.DateTimeField(blank=True, null=True)

    objects = UserManager()

    USERNAME_FIELD = 'correo'
    REQUIRED_FIELDS = ['nombres', 'apellidos']

    class Meta:
        db_table = 'usuarios'
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'

    def __str__(self):
        return f"{self.nombres} {self.apellidos}".title()

    def create_reset_token(self):
        self.reset_password_token = get_random_string(50)
        self.reset_password_token_expires_at = timezone.now() + timedelta(hours=1)
        self.save()

    def clear_reset_token(self):
        self.reset_password_token = None
        self.reset_password_token_expires_at = None
        self.save()
