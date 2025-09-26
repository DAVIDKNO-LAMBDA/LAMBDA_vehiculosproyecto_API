from django.db import models
from unidecode import unidecode



class BaseModel(models.Model):
    # Campo para registrar la fecha y hora de creación del objeto.
    # auto_now_add=True: se establece automáticamente al crear el registro.
    creado = models.DateTimeField(
        auto_now_add=True, 
        verbose_name="Fecha de creación"
    )
    
    # Campo para el estado lógico (activo/inactivo) del objeto.
    estado = models.BooleanField(
        default=True, 
        verbose_name="Estado"
    )
        
    # @property: Decorador que permite llamar a esta función como si fuera
    # un atributo (e.g., mi_objeto.get_estado).
    @property
    def get_estado(self):
        # Devuelve 'Activo' o 'Inactivo' basado en el valor booleano de 'estado'.
        # Asegúrate de usar 'estado' o 'activo' según cómo lo definas en tu modelo.
        # En tu imagen, parece usar 'activo', pero tu campo se llama 'estado',
        return "Activo" if self.estado else "Inactivo"
# Create your models here.

# =================================================================
# UTILIDADES PARA MANEJO DE ARCHIVOS Y RUTAS
# =================================================================

def normalizar_ruta(ruta: str) -> str:
    """
    Normaliza la ruta eliminando caracteres especiales, espacios y 
    convirtiendo la cadena a minúsculas para un manejo seguro de archivos.
    
    Args:
        ruta (str): La cadena de texto a normalizar (e.g., nombre de archivo).
        
    Returns:
        str: La ruta o nombre de archivo normalizado.
    """
    # 1. Convierte caracteres acentuados a su equivalente sin acento (e.g., 'á' -> 'a')
    ruta = unidecode(ruta)
    
    # 2. Reemplaza cualquier espacio en blanco con guiones bajos '_'
    ruta = ruta.replace(' ', '_')
    
    # 3. Elimina caracteres especiales, dejando solo: 
    #    - Letras (a-z)
    #    - Números (0-9)
    #    - Guiones bajos (_)
    #    - Guiones medios (-)
    #    - Barras diagonales (/)
    #    - Puntos (.) - crucial para mantener la extensión del archivo
    ruta = re.sub(r'[^a-zA-Z0-9_\-/\.]', '', ruta)
    
    # 4. Convierte toda la cadena a minúsculas
    ruta = ruta.lower()
    
    return ruta

def guardar_archivo(instance, filename: str) -> str:
    """
    Genera la ruta normalizada y completa donde se guardará un archivo 
    en el sistema de almacenamiento de Django (ej: Media Root).

    Asume que el modelo 'instance' tiene un método o atributo 
    'ruta_archivo' que define el directorio base.
    
    Args:
        instance: La instancia del modelo al que pertenece el archivo.
        filename (str): El nombre original del archivo subido.
        
    Returns:
        str: La ruta final normalizada para el archivo.
    """
    # Se construye la ruta completa uniendo la ruta base de la instancia 
    # (por ejemplo, 'productos/fotos/') y el nombre del archivo.
    # Nota: Se debe asegurar que 'instance.ruta_archivo' esté definido 
    # en el modelo o en la instancia.
    full_path = f"{instance.ruta_archivo}/{filename}"
    
    # Se normaliza la ruta completa usando la función anterior.
    normalized_path = normalizar_ruta(full_path)
    
    return normalized_path



