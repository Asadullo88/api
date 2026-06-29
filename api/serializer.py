from core.models import Book
from rest_framework import serializers


class BaseSerailizers(serializers.ModelSerializer):

    def to_representation(self, instance):
        data = super().to_representation(instance)
        data['created_at'] = instance.created_at.strftime("%Y-%m-%d %H:%M")

        return data




class BookSerializers(BaseSerailizers):
    class Meta:
        model = Book
        fields = '__all__'


class BookListSerializers(BaseSerailizers):
    class Meta:
        model = Book
        fields = ['name','reyting','img','created_at']

