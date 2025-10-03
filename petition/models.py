from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Petition(models.Model):
    name = models.CharField(max_length=255)
    count = models.IntegerField(default=0)
    creator = models.ForeignKey(User, on_delete=models.CASCADE)
    voters = models.ManyToManyField(User, related_name="voted_petitions", blank=True)
    date = models.DateTimeField(auto_now_add=True)
    def __str__ (self):
        return self.name