from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from .models import Property
from .serializers import PropertySerializer


@api_view(["GET"])
def property_list(request):
    properties = Property.objects.all()
    serializer = PropertySerializer(properties, many=True, context={"request": request})
    return Response(serializer.data)


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def property_create(request):
    serializer = PropertySerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)


@api_view(["GET"])
def property_detail(request, pk):
    try:
        property = Property.objects.get(pk=pk)
    except Property.DoesNotExist:
        return Response({"error": "Not found"}, status=404)

    serializer = PropertySerializer(property, context={"request": request})
    return Response(serializer.data)


@api_view(["PUT"])
@permission_classes([IsAuthenticated])
def property_update(request, pk):
    try:
        property = Property.objects.get(pk=pk)
    except Property.DoesNotExist:
        return Response({"error": "Not found"}, status=404)

    serializer = PropertySerializer(property, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=400)


@api_view(["DELETE"])
@permission_classes([IsAuthenticated])
def property_delete(request, pk):
    try:
        property = Property.objects.get(pk=pk)
    except Property.DoesNotExist:
        return Response({"error": "Not found"}, status=404)

    property.delete()
    return Response({"message": "Deleted successfully"})


# === FAVORITES ===

@api_view(["POST"])
@permission_classes([IsAuthenticated])
def add_favorite(request, property_id):
    user = request.user
    property_obj = get_object_or_404(Property, pk=property_id)
    user.favorites.add(property_obj)
    return Response({"message": "Property added to favorites"}, status=201)


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def remove_favorite(request, property_id):
    user = request.user
    property_obj = get_object_or_404(Property, pk=property_id)
    user.favorites.remove(property_obj)
    return Response({"message": "Property removed from favorites"}, status=200)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def list_favorites(request):
    user = request.user
    favorites = PropertySerializer(user.favorites.all(), many=True, context={"request": request}).data
    return Response({"favorites": favorites}, status=200)
