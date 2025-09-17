from django.db import models

class TopWords(models.Model):
    word = models.CharField(max_length=100)
    frequency = models.IntegerField()

    def __str__(self):
        return self.word