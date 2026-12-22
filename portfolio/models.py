from django.db import models


class Event(models.Model):
    title = models.CharField(max_length=200)
    city = models.CharField(max_length=100)
    event_date = models.DateTimeField()
    available_seats = models.PositiveIntegerField()
    description = models.TextField()

    def __str__(self):
        return self.title
