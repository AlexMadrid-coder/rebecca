from django import serializers
from models import User

class UserSerializer(serializers.Serializer):
    class Meta:
        fields = '__all__'
        model = User
        
    def create(self, validated_data):
        return User.objects.create(**validated_data)