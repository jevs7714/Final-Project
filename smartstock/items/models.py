from django.db import models

class Item(models.Model):
    i_id = models.IntegerField(primary_key=True)
    i_name = models.CharField(max_length=64)
    i_category = models.CharField(max_length=64)
    i_price = models.FloatField()
    i_quantity = models.IntegerField()
