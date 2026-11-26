from django.db import models

# Create your models here.
class Book(models.Model):
    title = models.CharField(max_length=100)
    author_name = models.CharField(max_length=100)
    description = models.TextField()
    category=models.CharField(max_length=100,blank=True,null=True)
    rating = models.IntegerField()
    image = models.ImageField(upload_to="books/")
    pdf=models.FileField(upload_to="books/pdfss/",blank=True,null=True)
    view_count = models.IntegerField(default=0)

    def __str__(self):
        return self.title