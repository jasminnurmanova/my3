from django.db import models

class ApteraCategory(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Aptera(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    category = models.ForeignKey(ApteraCategory, on_delete=models.CASCADE, related_name='apteras')
    release_year = models.PositiveIntegerField()
    image = models.ImageField(upload_to='aptera_images/', blank=True, null=True)
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.release_year})"

class Client(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    apteras = models.ManyToManyField(Aptera, related_name='clients', blank=True)
    joined_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name
