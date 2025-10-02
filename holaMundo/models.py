from django.db import models

class users(models.Model):
    realname = models.CharField(max_length=70)
    username = models.CharField(max_length=70, unique=True)
    email = models.CharField(max_length=70, unique=True)
    gender= models.CharField(max_length=70)
    password = models.CharField(max_length=70)

    def __str__(self):
        return f"{self.username, self.realname, self.email, self.gender, self.password, self.id}"