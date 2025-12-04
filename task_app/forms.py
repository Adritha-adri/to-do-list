from django import forms
from task_app.models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['Task_name', 'priority', 'user', 'is_completed']

        