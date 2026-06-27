from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import UserRegistration
from .serializers import UserSerializer

@api_view(['GET'])
def users(request):

    data = UserRegistration.objects.all()

    serializer = UserSerializer(
        data,
        many=True
    )

    return Response(serializer.data)