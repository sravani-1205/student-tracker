from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path(
        'assignments/',
        views.assignments,
        name='assignments'
    ),

    path(
        'add/',
        views.add_assignment,
        name='add_assignment'
    ),

    path(
        'submit/<int:id>/',
        views.submit_assignment,
        name='submit_assignment'
    ),
]