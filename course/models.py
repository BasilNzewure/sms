
from django.db import models
from Course_Category.models import Course_Category
from ckeditor.fields import RichTextField
from tinymce.models import HTMLField

course_choices = [
            ('Onsite', 'Onsite'),
            ('Online', 'Online'),
            ('Hybrid', 'Hybrid'), 
            ('Corporate', 'Corporate'),
            ('All Modes', 'All Modes'),
            ]

course_ids = [('WD101', 'WD101'), ('WAP103', 'WAP103'), ('DA-MA101', 'DA-MA101'), ('DA-LE102', 'DA-LE102'), 
              ('DA-GEN103', 'DA-GEN103'), ('SE105', 'SE105'), ('Py101', 'Py101'), ('JAVA102', 'JAVA102'), 
              ('MO105', 'MO105'), ('Oracle@AWS', 'Oracle@AWS'), ('OCI-MC2025', 'OCI-MC2025'), 
              ('OAD@AWS2025', 'OAD@AWS2025'),
              ('Oracle@Azure2025', 'Oracle@Azure2025'), ('ML101', 'ML101'), ('GenAI101', 'GenAI101'),
              ('UI-UX101', 'UI-UX101'), ('DS101', 'DS101'), ('FSTD105', 'FSTD105'), ('GRP101', 'GRP101'),
              ('DTM101', 'DTM101'), ('BCHD105', 'BCHD105'),
              ]


    
# Create your models here.
class Course(models.Model):
    Course_Id = models.CharField(max_length=100, choices=course_ids, default=1, unique=True)
    Course_Name = models.CharField(max_length=200)
    Title = models.CharField(max_length=200)
    Slug = models.SlugField(max_length=200, unique=True)
    Category = models.ForeignKey(Course_Category, on_delete=models.CASCADE)
    Mode = models.CharField(max_length=200, choices=course_choices, default='1')
    summary = RichTextField()
    Courseware = models.FileField(upload_to='download/', default='Download')
    Added_Date = models.DateField(auto_now_add=True)
    Date_Modified = models.DateField(auto_now=True)
    course_image = models.ImageField(upload_to='photo/course')
    
    class Meta:
        verbose_name = 'Course'
        verbose_name_plural = 'Courses'
    
    def __str__(self):
        return self.Course_Name