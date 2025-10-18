from django.db import models

# Create your models here.
class Movie(models.Model):
    title= models.CharField(max_length=100)
    description= models.CharField(max_length=250, blank=True, null=True )
    #image= models.ImageField(upload_to='media/movie/images/')
    image = models.ImageField(upload_to='movie/images/',default='movie/images/default.jpg',blank=True,null=True)

    url=models.URLField(blank=True)
    genre=models.CharField(blank=True, max_length=250)
    year=models.IntegerField(blank=True, null=True)

    def __str__(self):
        return self.title
 


    