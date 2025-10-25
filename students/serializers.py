from rest_framework import serializers
from . models import *
from accounts.serializers import *




class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = ['name', 'location']



class LearningSerializer(serializers.ModelSerializer):
    class Meta:
        model = LearningSkills
        fields = ['name', 'description']






class StudentSerializer(serializers.ModelSerializer):
    department_id = serializers.PrimaryKeyRelatedField(queryset = Department.objects.all(), write_only = True)
    learning_id = serializers.PrimaryKeyRelatedField(queryset = LearningSkills.objects.all(), write_only = True)

    department = DepartmentSerializer(read_only = True)
    learning = LearningSerializer(read_only = True)
    user = UserSerializer(read_only = True)

    class Meta:
        model = Students
        fields = ['firstname', 'lastname', 'email', 'phone', 'semester', 'section','department_id','learning_id', 'department', 'learning', 'user',  'joined_date']


    def validate(self, attrs):
        email = attrs.get('email')
        phone = attrs.get('phone')
        department = attrs.get('department_id')
        learning = attrs.get('learning_id')

        if Students.objects.filter(email=email).exists():
            raise serializers.ValidationError("Email Already Exists")
        
        if Students.objects.filter(phone=phone).exists():
            raise serializers.ValidationError("Phone Number Already Exists")
        
        if not Department.objects.filter(id=department.id).exists():
            raise serializers.ValidationError("Department is not found")
        
        if not LearningSkills.objects.filter(id=learning.id).exists():
            raise serializers.ValidationError("Learning Skill is not found")
        
        return attrs
    

    def create(self, validated_data):
        department = validated_data.pop('department_id')
        learning = validated_data.pop('learning_id')

        validated_data['department'] = department
        validated_data['learning'] = learning

        student = Students.objects.create(**validated_data)
        student.save()
        return student
    
    