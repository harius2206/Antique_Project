from django.db import models

class Collector(models.Model):
    name = models.CharField(max_length=255)
    contact_info = models.EmailField()

    def __str__(self):
        return self.name

class AntiqueExhibit(models.Model):
    title = models.CharField(max_length=255)
    origin_year = models.IntegerField()
    estimated_value = models.DecimalField(max_digits=12, decimal_places=2)
    description = models.TextField(blank=True)
    collector = models.ForeignKey(Collector, on_delete=models.CASCADE, related_name='exhibits')

    def __str__(self):
        return f"{self.title} ({self.origin_year})"