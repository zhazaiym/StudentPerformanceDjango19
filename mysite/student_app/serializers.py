from rest_framework import serializers

class StudentPerformanceSerializers(serializers.Serializer):
    gender = serializers.CharField(max_length=50)
    race_ethnicity = serializers.CharField(max_length=32)
    parental_education =  serializers.CharField(max_length=50)
    lunch = serializers.CharField(max_length=30)
    test_preparation = serializers.CharField(max_length=50)
    reading_score = serializers.IntegerField()
    math_score = serializers.IntegerField()
