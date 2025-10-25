from rest_framework import serializers
from django.contrib.auth import get_user_model, password_validation

User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('student', 'Student'),
        ('teacher', 'Teacher'),
    )

    role = serializers.ChoiceField(choices=ROLE_CHOICES)
    password = serializers.CharField(write_only=True, required=True)
    confirm_password = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User
        fields = ['firstname', 'lastname', 'email', 'phone', 'role', 'password', 'confirm_password']
        extra_kwargs = {
            'password': {'write_only': True},
            'confirm_password': {'write_only': True},
        }

    def validate(self, attrs):
        password = attrs.get('password')
        confirm_password = attrs.get('confirm_password')
        email = attrs.get('email')
        phone = attrs.get('phone')

        if User.objects.filter(email=email).exists():
            raise serializers.ValidationError({'email': 'Email is already in use.'})
        
        if phone and User.objects.filter(phone=phone).exists():
            raise serializers.ValidationError({'phone': 'Phone number is already in use.'})
        
        if password != confirm_password:
            raise serializers.ValidationError({'password': 'Password and Confirm Password do not match.'})
        
        password_validation.validate_password(password)
        return attrs

    def create(self, validated_data):
        validated_data.pop('confirm_password')
        password = validated_data.pop('password')
        user = User.objects.create_user(password=password, **validated_data)
        return user



class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'firstname', 'lastname', 'email', 'phone', 'role', 'is_active', 'date_joined']



class PasswordChangeSerializer(serializers.Serializer):
    old_password = serializers.CharField(required=True)
    new_password = serializers.CharField(required=True)

    def validate_new_password(self, value):
        password_validation.validate_password(value, self.context['request'].user)
        return value
