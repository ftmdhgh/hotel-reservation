from rest_framework import generics, status
from rest_framework.response import Response

from .serializer import *

from django.contrib.auth import get_user_model

# Create your views here.
class CreateUserView(generics.CreateAPIView):
    serializer_class = UserSerializer

class RetrieveUserView(generics.RetrieveAPIView):
    serializer_class = GetDetailSerializer
    queryset = get_user_model().objects.all()
    lookup_field = 'email'

class ListUserView(generics.ListAPIView):
    serializer_class = GetDetailSerializer
    queryset = get_user_model().objects.all()

class UpdateUserView(generics.UpdateAPIView):
    serializer_class = UpdateUserSerializer
    queryset = get_user_model().objects.all()
    lookup_field = 'email'

class DeleteUserView(generics.DestroyAPIView):
    queryset = get_user_model().objects.all()
    lookup_field = 'email'

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response({'message': 'user deleted successfully!'}, status=status.HTTP_200_OK)