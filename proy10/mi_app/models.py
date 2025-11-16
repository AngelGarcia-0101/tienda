from django.db import models

# Create your models here.
class Producto(models.Model):
    # Llave primaria autoincremental
    id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    cantidad = models.IntegerField(default=0)
    precio = models.DecimalField(max_digits=8, decimal_places=2)

