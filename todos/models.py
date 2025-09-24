import uuid
from django.db import models

class Todo(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=255)
    done = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # optional extras
    due_date = models.DateField(null=True, blank=True)
    priority = models.IntegerField(default=2)  # 1=high,2=normal,3=low

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title
