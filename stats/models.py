from django.db import models

# Create your models here.

class Stats(models.Model):
    years_in_existence = models.IntegerField()
    students_count = models.IntegerField()
    on_time_batch = models.DecimalField(max_digits=10, decimal_places=1)
    certified_trainers = models.IntegerField()
    course_count = models.IntegerField()
    
    class Meta:
        verbose_name = "Stat"
        verbose_name_plural = "Stats"
    
    # def __str__(self):
    #     return self.years_in_existence
    
    