from django.db import models

class StudentPerformance(models.Model):
    gender = models.CharField(max_length = 50)
    race_ethnicity = models.CharField(max_length = 32)
    parental_education = models.CharField(max_length = 50)
    lunch = models.CharField(max_length = 30)
    test_preparation = models.CharField(max_length = 50)
    reading_score = models.IntegerField()
    math_score = models.IntegerField()



