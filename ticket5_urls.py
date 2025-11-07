from django.urls import path
from . import ticket4_views

urlpatterns = [
    path('', ticket4_views.ticket_list, name='ticket_list'),
    path('new/', ticket4_views.ticket_create, name='ticket_create'),
    path('edit/<int:pk>/', ticket4_views.ticket_update, name='ticket_update'),
    path('delete/<int:pk>/', ticket4_views.ticket_delete, name='ticket_delete'),
]