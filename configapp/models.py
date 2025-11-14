from django.db import models


class Category(models.Model):
    title = models.CharField(max_length=100)

    def __str__(self):
        return self.title


class Product(models.Model):  # oldingi News
    title = models.CharField(max_length=100, verbose_name='Nomi')
    description = models.TextField(blank=True, null=True, verbose_name='Tavsif')
    price = models.FloatField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    photo = models.ImageField(upload_to='photo/%Y/%m/%d', blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, default=1)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title
