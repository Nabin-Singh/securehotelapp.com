import datetime
from django.db import models

class Amenities(models.Model): 
    GEEKS_CHOICES = [('PROPERTY', 'PROPERTY'),('ROOM', 'ROOM'),]     
    amenities_name = models.CharField("Amenities Name", max_length=100)    
    amenities_type = models.CharField("Amenities Type", max_length=50, choices = GEEKS_CHOICES)
    am_add_date = models.DateField(default=datetime.date.today,blank=False,null=False)

    class Meta:
        db_table = "amenities"
        # get_latest_by = 'hotel_chain_id'

    def __str__(self):
        return self.amenities_name

