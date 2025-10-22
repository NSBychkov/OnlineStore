from django.shortcuts import render
from .serializers import ItemSerializer, OrderSerializer, ItemEditSerializer
from rest_framework.viewsets import ModelViewSet
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Item


class ItemsPage(ModelViewSet):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer


class OrderAdd(APIView):
    def post(self, req):
        order = OrderSerializer(data=req.data)

        if order.is_valid():
            order.save()
            return Response({'result': 'Пару секунд...'})

        return Response({'result':'Ошибка в форме'})
    
class ItemEdit(APIView):
    def put(self, req, *args, **kwargs):

        object=Item.objects.filter(slug=kwargs["slug"])[0]
        
        edit=ItemEditSerializer(data=req.data, instance=object)

        if edit.is_valid():
            edit.save()
            return Response({'result': 'Пару секунд...'})

        return Response({'result':'Ошибка в форме'})


        # print(req.data['title'])
        # object.title=req.data.title
        # object.image=req.data.image
        # object.desc=req.data.desc
        # object.price=req.data.price

        # if object.is_valid():
        #     object.save()
        #     return Response({'result': 'Пару секунд...'})

        return Response({'result':'Ошибка в форме'})