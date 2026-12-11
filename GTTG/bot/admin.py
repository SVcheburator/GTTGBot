from django.contrib import admin

from .models import CycleDay, Exercise, MuscleGroup, TrainingCycle, User


@admin.register(MuscleGroup)
class MuscleGroupAdmin(admin.ModelAdmin):
    search_fields = ['name']


@admin.register(Exercise)
class ExerciseAdmin(admin.ModelAdmin):
    list_display = ['name', 'muscle_group']
    list_filter = ['muscle_group']
    search_fields = ['name']


@admin.register(TrainingCycle)
class TrainingCycleAdmin(admin.ModelAdmin):
    list_display = ['name', 'user']
    search_fields = ['name']


@admin.register(CycleDay)
class CycleDayAdmin(admin.ModelAdmin):
    list_display = ['cycle', 'day_number', 'is_training_day']
    filter_horizontal = ['muscle_groups', 'default_exercises']

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['id', 'telegram_id', 'username', 'current_cycle', 'created_at']
    list_filter = ['created_at']
    search_fields = ['username', 'telegram_id']
    readonly_fields = ['created_at']