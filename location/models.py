from django.db import models


class Province(models.Model):
    name = models.CharField(max_length=100)
    name_ur = models.CharField(
        max_length=100, blank=True
    )  # Urdu naam ke liye

    def __str__(self):
        return self.name


class City(models.Model):
    name = models.CharField(max_length=100)
    name_ur = models.CharField(
        max_length=100, blank=True
    )  # Urdu naam ke liye
    province = models.ForeignKey(Province, on_delete=models.CASCADE)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)

    def __str__(self):
        return f"{self.name}, {self.province}"