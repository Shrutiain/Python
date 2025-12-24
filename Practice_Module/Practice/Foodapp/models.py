from django.db import models

# Create your models here.
class Item(models.Model):
    
        def __str__(self):
              return self.item_name
        

        item_name=models.CharField(max_length=122)
        item_desc=models.CharField(max_length=122)
        item_price=models.IntegerField()
        item_image=models.CharField(max_length=5000,default='https://www.freeiconspng.com/thumbs/load-icon-png/load-icon-png-8.png')