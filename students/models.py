from django.db import models
from accounts.models import User



class Department(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=200)

    def __str__(self):
        return self.name
    


class LearningSkills(models.Model):
    name = models.CharField(max_length=200)
    description = models.CharField(max_length=200)


    def __str__(self):
        return f"{self.name} - {self.description}"
    



class Students(models.Model):
    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    phone = models.CharField(max_length=100)
    semester = models.IntegerField()
    section = models.CharField()
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    learning = models.ForeignKey(LearningSkills, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='students', null=True, blank=True)
    joined_date = models.DateTimeField(auto_now_add=True)



    def __str__(self):
        return f"{self.firstname} - {self.lastname} - {self.email} - {self.learning.name}"
    
    