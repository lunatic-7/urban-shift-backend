from rest_framework import serializers
from .models import Property

class PropertySerializer(serializers.ModelSerializer):
    is_favorite = serializers.SerializerMethodField()

    class Meta:
        model = Property
        fields = "__all__"  # Include all fields plus is_favorite

    def get_is_favorite(self, obj):
        request = self.context.get("request")
        if request and request.user.is_authenticated:
            return obj in request.user.favorites.all()
        return False
