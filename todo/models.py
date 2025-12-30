from django.db import models

# Create your models here.
class Todo(models.Model):
    task=models.CharField(max_length=1000)
    description=models.TextField(blank=True)
    status=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    due_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.task;