from django.db import models
from django.utils.text import slugify


class Product(models.Model):

    BRAND_CHOICES = [
        ('foton', 'Foton'),
        ('maxus', 'Maxus'),
        ('jetour', 'Jetour'),
        ('changan', 'Changan'),
        ('spare', 'Spare Parts'),
    ]

    brand = models.CharField(max_length=50, choices=BRAND_CHOICES, default='spare')

    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField()

    image1 = models.ImageField(upload_to='products/', blank=True, null=True)
    image2 = models.ImageField(upload_to='products/', blank=True, null=True)
    image3 = models.ImageField(upload_to='products/', blank=True, null=True)
    image4 = models.ImageField(upload_to='products/', blank=True, null=True)
    image5 = models.ImageField(upload_to='products/', blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class Blog(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='blogs/')
    created_at = models.DateField()

    def __str__(self):
        return self.title


# ✅ FIXED Popular Model
class Popular(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='popular_items')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.product.title