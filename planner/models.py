<<<<<<< HEAD

from django.db import models

# In planner/models.py
class Meal(models.Model):
    WEEK_DAYS = [
        ('monday', 'Monday'),
        ('tuesday', 'Tuesday'),
        ('wednesday', 'Wednesday'),
        ('thursday', 'Thursday'),
        ('friday', 'Friday'),
        ('saturday', 'Saturday'),
        ('sunday', 'Sunday'),
    ]
    
    MEAL_TYPES = [
        ('1', 'Breakfast'),
        ('2', 'Lunch'),
        ('3', 'Dinner'),
        ('4', 'Snacks'),
    ]
    
    name = models.CharField(max_length=100)
    week_day = models.CharField(max_length=10, choices=WEEK_DAYS)  # This is essential
    meal_type = models.CharField(max_length=1, choices=MEAL_TYPES)
    
    def __str__(self):
        return self.name

=======
from django.db import models

# Create your models here.
>>>>>>> 674034978f0862783272398f50a9c3ad54ab547b
