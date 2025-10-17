from django.contrib import admin
from .models import Animal, Species, Enclosure, Employee, FeedingSchedule, Visitor

admin.site.register(Animal)
admin.site.register(Species)
admin.site.register(Enclosure)
admin.site.register(Employee)
admin.site.register(FeedingSchedule)
admin.site.register(Visitor)
