from django.urls import path

from .views import (
    pull_travel_data,
    get_records,
    approve_record,
)

urlpatterns = [

    path('travel/', pull_travel_data),

    path('records/', get_records),

    path('approve/<int:pk>/', approve_record),
]