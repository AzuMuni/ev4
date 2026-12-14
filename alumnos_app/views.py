from django.shortcuts import render
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Alumno
from .serializers import AlumnoSerializer

# Create your views here.
@api_view(['POST', 'PUT'])
@permission_classes([IsAuthenticated])
def crear_alumno(request): # data => request.data
    serializado = AlumnoSerializer(data=request.data) # Serializar = Convertir al lenguaje

    if serializado.is_valid():
        serializado.save()
        return Response(serializado.data, status=status.HTTP_201_CREATED)

    return Response(serializado.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def listar_alumnos(request):
    serializador = AlumnoSerializer(Alumno.objects.all(), many=True)

    return Response(serializador.data, status=status.HTTP_200_OK)


@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def modificar_alumnos(request, id):
    try:
        alumno_obtenido = Alumnos.objects.get(id=id)
        # partial=True permite enviar solo los campos que se desean modificar (propio de PATCH)
        serializado = AlumnoSerializer(alumno_obtenido, data=request.data, partial=True)

        if serializado.is_valid():
            serializado.save()
            return Response(serializado.data, status=status.HTTP_200_OK)

        # si los datos no son válidos, se informan los errores al cliente
        return Response(serializado.errors, status=status.HTTP_400_BAD_REQUEST)

    except Alumno.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    except:  # Excepción general
        return Response(status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def eliminar_alumno(request, id):
    try:
        alumno_obtenido = Alumno.objects.get(id=id)
        alumno_obtenido.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

    except Alumno.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    except: # Excepción general
        return Response(status=status.HTTP_400_BAD_REQUEST)