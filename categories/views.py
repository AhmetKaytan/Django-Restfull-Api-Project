from django.shortcuts import render
from rest_framework.response import Response
from .models import Category
from .import serializers
from rest_framework.decorators import api_view
from rest_framework import status
from django.db.models.deletion import RestrictedError

@api_view(['GET', 'POST'])
def category_list(request):
    if request.method == "GET":
        categories = Category.objects.all()
        serializer = serializers.CategorySerializer(categories, many=True)
        return Response(serializer.data)
    elif request.method == "POST":
        serializer = serializers.CategoryCreateUpdateSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors , status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET','PUT','PATCH','DELETE'])
def category_details_update_delete(request, pk):
    try:
        category = Category.objects.get(pk=pk)
    except Category.DoesNotExist:
        return Response({"error":"Category not found"}, status=status.HTTP_404_NOT_FOUND)
    if request.method == "GET":
        serializer = serializers.CategoryDetailSerializer(category)
        return Response(serializer.data)
    elif request.method == "DELETE":
        try:
            category.delete()
            return Response({"message":"Category deleted"},status=status.HTTP_204_NO_CONTENT)
        except RestrictedError:
            return Response({"message":"This category still has products. Cannot be deleted"},status=status.HTTP_400_BAD_REQUEST)
    elif request.method == "PUT":
        serializer = serializers.CategoryCreateUpdateSerializer(category,data=request.data)
    else:
        serializer = serializers.CategoryCreateUpdateSerializer(category,data=request.data, partial = True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



    