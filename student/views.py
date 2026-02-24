from rest_framework.views import APIView
from .models import Student
from .serializers import StudentSerializer
from rest_framework.response import Response
from rest_framework.decorators import authentication_classes,permission_classes
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.permissions import IsAuthenticated

# @authentication_classes([JWTAuthentication])
@permission_classes([IsAuthenticated])
class StudentList(APIView):
    def get(self,request):
        queryset = Student.objects.all()
        serializer = StudentSerializer(queryset,many=True)
        return Response(data=serializer.data)
    
    def post(self,request):
        data=request.data
        serializer = StudentSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message':f'Student Created named {serializer.data['name']}'})
        return Response(serializer.errors)
