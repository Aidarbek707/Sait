from django.db import models

class Teacher(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Subject(models.Model):
    title = models.CharField(max_length=100)

    def __str__(self):
        return self.title


class SchoolClass(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Task(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=50, null=True, blank=True)
    teacher = models.ForeignKey('Teacher', null=True, blank=True, on_delete=models.CASCADE)
    subject = models.ForeignKey('Subject', null=True, blank=True, on_delete=models.CASCADE)
    school_class = models.ForeignKey('SchoolClass', null=True, blank=True, on_delete=models.CASCADE)

    def __str__(self):
        return self.title
