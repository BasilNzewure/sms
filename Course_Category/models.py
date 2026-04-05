from django.db import models

# Create your models here.

class Course_Category(models.Model):
    Category_Name = models.CharField(max_length=200, unique=True)
    Slug = models.SlugField(max_length=200, unique=True)
    Description = models.TextField(max_length=255, blank=True)
    Cat_Image = models.ImageField(upload_to='photo/category', blank=True)
    
    class Meta:
        verbose_name = 'Course Category'
        verbose_name_plural = 'Course Categories'
    
    def __str__(self):
        return self.Category_Name
    
