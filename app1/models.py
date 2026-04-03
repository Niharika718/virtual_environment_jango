from django.db import models

# Create your models here.
class school(models.Model):
    scl_rid=models.IntegerField(null=True)
    scl_name=models.CharField(max_length=50)
    