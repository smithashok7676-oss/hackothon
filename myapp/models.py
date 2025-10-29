from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    ROLE_CHOICES = [
        ('user', 'User'),
        ('municipal', 'Municipal'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='user')
    points = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.user.username} - {self.role}"

class UserPoints(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    total_points = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.user.username} - {self.total_points} points"

class PointTransaction(models.Model):
    ACTION_CHOICES = [
        ('disposal', 'Correct Disposal'),
        ('report', 'Waste Report'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    action_type = models.CharField(max_length=20, choices=ACTION_CHOICES)
    waste_type = models.CharField(max_length=20, blank=True, null=True)
    points = models.IntegerField()
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.action_type} - {self.points} points"

class WasteReport(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('In Progress', 'In Progress'),
        ('Cleaned', 'Cleaned'),
    ]

    WASTE_TYPE_CHOICES = [
        ('Plastic', 'Plastic'),
        ('Organic', 'Organic'),
        ('Metal', 'Metal'),
        ('Paper', 'Paper'),
        ('Glass', 'Glass'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='waste_reports/')
    latitude = models.FloatField()
    longitude = models.FloatField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    waste_type = models.CharField(max_length=20, choices=WASTE_TYPE_CHOICES, blank=True, null=True)
    assigned_team = models.CharField(max_length=100, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Waste Report by {self.user.username} at {self.created_at}"
