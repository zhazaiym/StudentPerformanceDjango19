from django.urls import path
from .views import StudentPredict

urlpatterns = [
    path('predict/', StudentPredict.as_view(), name='students_predict')
]