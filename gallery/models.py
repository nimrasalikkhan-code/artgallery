from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class artwork(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE , related_name='artwork')
    title = models.TextField(max_length=150)
    description=models.TextField(blank=True)
    image=models.ImageField( upload_to='artwork/')
    created_at = models.DateTimeField(auto_now_add=True)
    
class Meta:
    ordering = ['-created_at']

        
        
    def __init__(self):
            return self.title