from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from core.models import Book
from api.serializer import BookSerializers,BookListSerializers
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema

# Override the global DjangoModelPermissionsOrAnonReadOnly class



@api_view(['GET'])
@permission_classes([IsAuthenticatedOrReadOnly])
def book_list(request):
    books = Book.objects.all()
    serializers = BookListSerializers(books,many=True)

    return Response(serializers.data,status=status.HTTP_200_OK)


@api_view(["GET"])
def book_detail_list(request,pk):
    book = Book.objects.get(pk=pk)
    serializer = BookSerializers(book)

    return Response(serializer.data,status=status.HTTP_200_OK)




@swagger_auto_schema(
    request_body=BookSerializers,
    method='POST',
)
@api_view(["POST"])
def book_post_view(request):
    # data  = request.data
    serializer = BookSerializers(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)

@swagger_auto_schema(
    request_body=BookSerializers,
    method='PUT',
)
@api_view(["PUT"])
def book_update_view(request,pk):
    try:
        book = Book.objects.get(pk=pk)
    except Book.DoesNotExist:
        return Response({"error":'Book not found'},status=status.HTTP_404_NOT_FOUND)

    serializer = BookSerializers(book,data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_200_OK)
    else:
        return Response({"error":serializer.errors},status=status.HTTP_400_BAD_REQUEST)




@api_view(["DELETE"])
def book_delete_view(request,pk):
    try:
        book = Book.objects.get(pk=pk)
    except Book.DoesNotExist:
        return Response({"error":'Book not found'},status=status.HTTP_404_NOT_FOUND)

    book.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)