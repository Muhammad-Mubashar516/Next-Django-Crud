from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=50)
    description = models.TextField(blank=True, default="")
    # Images & PDF
    image = models.ImageField(upload_to='product_images/', blank=True, null=True)
    pdf = models.FileField(upload_to='product_pdfs/', blank=True, null=True)
    
    # 👇 YEH FIELD MISSING THI, ISAY ZAROOR ADD KAREIN
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name