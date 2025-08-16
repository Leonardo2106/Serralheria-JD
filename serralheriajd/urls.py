from django.urls import path
from serralheriajd.views import index

urlpatterns = [
    path('', index, name='index'),
]