from django.db import models

# Create your models here.



class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class ServiceRequest(models.Model):    # AbstractUser VS models.Model: We use AbstractUser when extending Django's standard user functionality, and models.Model when defining a general database model from scratch.

    title = models.CharField(max_length=200)
    description = models.TextField()


    class Status(models.TextChoices):
        OPEN = "OPEN", "Open"
        ASSIGNED = "ASSIGNED", "Assigned"
        IN_PROGRESS = "IN_PROGRESS", "In Progress"
        RESOLVED = "RESOLVED", "Resolved"
        CLOSED = "CLOSED", "Closed"

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.OPEN
    )

    class Priority(models.TextChoices):
        LOW = "LOW", "low"
        MEDIUM = "MEDIUM", "medium"
        HIGH = "HIGH", "high"

    priority = models.CharField(
        max_length=10,
        choices=Priority.choices,
        default=Priority.MEDIUM
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    owner = models.ForeignKey(
    "users.User",
    on_delete=models.PROTECT,
    related_name="service_requests"
    )

    assigned_to = models.ForeignKey(
    "users.User",   
    on_delete=models.SET_NULL,
    null=True,
    blank=True,
    related_name="assigned_requests"
    )

    category = models.ForeignKey(
    Category,
    on_delete=models.PROTECT,
    null=True,
    blank=True,
    related_name="service_requests"
)


