from django.db import models

# Create your models here.
class student(models.Model):
    name = models.CharField(max_length=60)
    father_name = models.CharField(max_length=60)
    roll=models.CharField(max_length=25)
    department = models.CharField(max_length=60)
    city = models.CharField(max_length=60)

    class Meta:
        ordering = ['name']
        unique_together = (('name', 'roll'),)
        verbose_name = 'Student'
        verbose_name_plural = 'Students'

