from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Trainee
from .serializers import TraineeSerializer

@api_view([
    'GET','POST'
])
def trainee_api(request):
    if(request.method=='GET'):
        trainee=Trainee.objects.all()
        serializer=TraineeSerializer(trainee,many=True)
        return Response(serializer.data)
    elif(request.method=='POST'):
        serializer=TraineeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)
@api_view([
    'GET','PUT','DELETE'
])

def trainee_detail_api(request,id):
    trainee=Trainee.objects.get(id=id)
    if(request.method=='GET'):
        serializer=TraineeSerializer(trainee)
        return Response(serializer.data)
    elif(request.method=='PUT'):
        serializer=TraineeSerializer(trainee,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
    elif(request.method=='DELETE'):
        trainee.delete()
        return Response(status=204)
    else:
        return Response(serializer.errors, status=400)