from django.urls import path
from . import views

urlpatterns = [
    # Add task
    path('AddTask/', views.addtasks, name='addTask'),
    path('MarkAsDone/<int:pk>/',views.markasdone, name = 'markasdone'),
    path('MarkAsUndone/<int:pk>/',views.markasundone, name = 'markasundone'),
    path('DeleteTask/<int:pk>/',views.deletetask, name = 'deletetask'),
    path('EditTask/<int:pk>/',views.edittask, name= 'edit_task'),
]