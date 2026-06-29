from django.db import models

# Create your models here.




class Book(models.Model):
    MUQOVA=(
            ('Qatiq','Qatiq muqova'),
            ('orta','Ortacha muqova'),
            ('yupqa','yupqa muqova'),
        )
    name = models.CharField(max_length=255)
    img = models.ImageField(upload_to="book/img",null=True,blank=True)
    file = models.FileField(null=True,blank=True)
    muqova = models.CharField(max_length=15,choices=MUQOVA,default='yupqa',null=True,blank=True)
    reyting = models.FloatField()
    book_year = models.DateField(null=True,blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
