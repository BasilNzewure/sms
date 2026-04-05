from django.db import models

# Create your models here.

class Certifications(models.Model):
    name = models.CharField(max_length=150, null=False)
    logo = models.ImageField(upload_to='photo/certifications', null=False)
    
    
    class Meta:
        verbose_name = 'Certification'
        verbose_name_plural = 'Certifications'
    
    # def __str__(self):
    #     return self.name