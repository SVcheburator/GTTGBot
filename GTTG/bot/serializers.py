from datetime import datetime

from rest_framework import serializers

from .models import (
    CycleDay,
    Exercise,
    MuscleGroup,
    TrainingCycle,
    User,
    Workout,
    WorkoutExercise
)


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'


class MuscleGroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = MuscleGroup
        fields = '__all__'


class ExerciseSerializer(serializers.ModelSerializer):
    muscle_group = MuscleGroupSerializer(read_only=True)

    class Meta:
        model = Exercise
        fields = '__all__'


class CycleDaySerializer(serializers.ModelSerializer):
    default_exercises = serializers.PrimaryKeyRelatedField(
        many=True, queryset=Exercise.objects.all(), required=False
    )

    class Meta:
        model = CycleDay
        fields = ['id', 'cycle', 'day_number', 'is_training_day', 'muscle_groups', 'default_exercises', 'title']


class TrainingCycleSerializer(serializers.ModelSerializer):
    telegram_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = TrainingCycle
        fields = ['id', 'name', 'length', 'telegram_id']

    def create(self, validated_data):
        telegram_id = validated_data.pop('telegram_id')
        user, _ = User.objects.get_or_create(telegram_id=telegram_id)
        return TrainingCycle.objects.create(user=user, **validated_data)


class WorkoutExerciseSerializer(serializers.ModelSerializer):
    exercise = ExerciseSerializer(read_only=True)
    volume = serializers.SerializerMethodField()

    class Meta:
        model = WorkoutExercise
        fields = ['id', 'exercise', 'reps', 'weight', 'volume']

    def get_volume(self, obj):
        return obj.volume


class WorkoutSerializer(serializers.ModelSerializer):
    exercises = WorkoutExerciseSerializer(many=True, read_only=True)
    muscle_groups = MuscleGroupSerializer(many=True, read_only=True)
    telegram_id = serializers.IntegerField(write_only=True, required=False)
    cycle_day = CycleDaySerializer(read_only=True)
    cycle_day_id = serializers.PrimaryKeyRelatedField(source='cycle_day', queryset=CycleDay.objects.all(), write_only=True, required=False)
    total_volume = serializers.SerializerMethodField()

    class Meta:
        model = Workout
        fields = ['id', 'date', 'user', 'telegram_id', 'is_from_plan', 'muscle_groups', 'exercises', 'cycle_day', 'cycle_day_id', 'total_volume']
        read_only_fields = ['id', 'date']

    def get_total_volume(self, obj):
        return obj.total_volume
    
    def to_representation(self, instance):
        ret = super().to_representation(instance)
        if isinstance(instance.date, datetime):
            ret['date'] = instance.date.date().isoformat()
        return ret
