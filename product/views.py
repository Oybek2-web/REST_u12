from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.generics import get_object_or_404
from rest_framework.views import APIView, Response
from product.models import Product
from product.serializers import ProductSerializer


from product.serializers import ProductListSerializers, ProductCreateSerializers, ProductUpdateSerializers

class ProductListAPIView(APIView):
    def get(self, request, *args, **kwargs):
        product = Product.objects.all()
        serializers = ProductListSerializers(product, many=True)
        return Response(serializers.data)

class ProductCreateAPIView(APIView):
    def post(self, request):
        serializer = ProductCreateSerializers(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

class ProductRetrieveAPIView(APIView):
    def get(self, request, *args, **kwargs):
        pk=kwargs.get('pk')
        if pk:
            product = Product.objects.get(pk=pk)
            serializers = ProductListSerializers(product)
            return Response(serializers.data)

class ProductRetrieveUpdateAPIView(APIView):
    def put(self, request, *args, **kwargs):
        pk = kwargs.get('pk')
        if pk:
            product = Product.objects.get(pk=pk)
            serializers = ProductUpdateSerializers(product)
            return Response(serializers.data)

class ProductDeleteAPIView(APIView):
    def delete(self, request, *args, **kwargs):
        product = Product.objects.get('pk')
        product.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# @api_view(['GET', 'POST'])
# def product_list(request):
#     if request.method == 'GET':
#         products = Product.objects.all()
#         serializer = ProductSerializer(products, many=True)
#         return Response(serializer.data)
#     elif request.method == 'POST':
#         serializer = ProductSerializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data, status=status.HTTP_201_CREATED)
#
#
# @api_view
# def product_detail(request, pk):
#     product = get_object_or_404(Product)
#     if request.mehton == 'GET':
#         return Response(ProductSerializer(product).data)
#     if request.method in ('PUT', 'PATCH'):
#         partial = request.method == 'PATCH'
#         serializer = ProductSerializer(product, partial=partial)
#         serializer.is_valid()
#         return Response(serializer.data)
#
#     product.delete()
#     return Response(status=status.HTTP_204_NO_CONTENT)




class ProductDetailAPIView(APIView):
    def get_object(self, pk):
        return get_object_or_404(Product, pk=pk)

    def get(self, request, pk):
        obj = self.get_object(pk)
        return Response(self.Serializers(obj).data)

    def put(self, request, pk):
        serializer = self.Serializers(
            self.get_object(pk), data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def patch(self, request, pk):
        serializer = self.Serializers(
            self.get_object(pk),
            data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        self.get_object(pk).delete()
        return Response(
            status=status.HTTP_204_NO_CONTENT)


class ProductListAPIView2(APIView):
    def get(self, request):
        products = Product.objects.all()
        serializer = self.Serializers(
            products, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = self.Serializers(
            data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED)