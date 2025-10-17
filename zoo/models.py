from django.db import models

class Animal(models.Model):
    name = models.CharField(max_length=100)
    species = models.ForeignKey('Species', on_delete=models.CASCADE)
    birth_date = models.DateField()
    health_status = models.CharField(max_length=50)
    arrival_date = models.DateField() 

class Species(models.Model):
    name = models.CharField(max_length=100)
    latin_name = models.CharField(max_length=100) 
    conservation_status = models.CharField(max_length=50)
    natural_habitat = models.CharField(max_length=100)
    diet_type = models.CharField(max_length=50) 

class Enclosure(models.Model):
    name = models.CharField(max_length=100)
    type = models.CharField(max_length=50) 
    area = models.DecimalField(max_digits=8, decimal_places=2) 
    capacity = models.IntegerField() 
    temperature = models.DecimalField(max_digits=4, decimal_places=1)

class Employee(models.Model):
    first_name = models.CharField(max_length=50) 
    last_name = models.CharField(max_length=50) 
    position = models.CharField(max_length=100) 
    hire_date = models.DateField() 
    phone_number = models.CharField(max_length=20)

class FeedingSchedule(models.Model):
    animal = models.ForeignKey(Animal, on_delete=models.CASCADE) 
    food_type = models.CharField(max_length=100)
    feeding_time = models.TimeField()
    quantity = models.CharField(max_length=50)
    days_of_week = models.CharField(max_length=50)

class Visitor(models.Model):
    ticket_number = models.CharField(max_length=20) 
    visit_date = models.DateField() 
    visit_time = models.TimeField()
    ticket_type = models.CharField(max_length=50)
    group_size = models.IntegerField()