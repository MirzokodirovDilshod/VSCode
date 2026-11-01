# Django REST Framework (DRF) Views va Flash Sale Tizimi

---

## 1. Class-Based Views: Generic Views

`generics` moduli orqali kam kod yozib, ma'lumotlarni ro'yxat shaklida chiqarish (`GET`) va yangi ma'lumot qo'shish (`POST`) funksiyalarini amalga oshirish.

```python
# Django REST Framework'dan tayyor generics klaslarini import qilamiz
from rest_framework import generics

# Modellardan Product modelini import qilamiz
from .models import Product

# Serializer'dan ProductSerializer klassini import qilamiz
from .serializers import ProductSerializer


class ProductListCreate(generics.ListCreateAPIView):
    """
    generics.ListCreateAPIView - ushbu klas tayyor holda:
    1. GET so'rovi uchun barcha mahsulotlar ro'yxatini qaytaradi (List).
    2. POST so'rovi uchun yangi mahsulot yaratadi (Create).
    """

    # Baza orqali olinadigan ma'lumotlar to'plami (QuerySet)
    queryset = Product.objects.all()

    # Ma'lumotlarni JSON shakliga o'tkazib beruvchi serializer klasi
    serializer_class = ProductSerializer
```

---

## 2. Class-Based Views: APIView

`APIView` har bir so'rov turini (`GET`, `POST` va h.k.) qo'lda batafsil boshqarish va moslashtirish imkonini beradi.

```python
# Django REST Framework'dan asosiy APIView va Response klaslarini import qilamiz
from rest_framework.views import APIView
from rest_framework.response import Response

# Modellardan va serializer'dan kerakli klaslarni import qilamiz
from .models import Product
from .serializers import ProductSerializer


class ProductListRetrieveCreateView(APIView):
    """
    APIView yordamida mantiqni to'liq o'zimiz nazorat qilamiz.
    GET so'rovida bitta yoki barcha mahsulotlarni, POST so'rovida esa yangisini yaratamiz.
    """

    def get(self, request, *args, **kwargs):
        """
        GET so'rovlarini qayta ishlovchi metod.
        URL'dan 'pk' (ID) kelsa bitta mahsulotni, aks holda hammasini qaytaradi.
        """
        # URL parametrlari orasida 'pk' (primary key / id) bor-yo'qligini tekshiramiz
        if kwargs.get("pk"):
            # Bitta mahsulotni ID bo'yicha bazadan olamiz
            product = Product.objects.get(pk=kwargs.get("pk"))
            # Bitta obyekt bo'lgani uchun many=False (standart qiymat)
            serializer = ProductSerializer(product, many=False)
            return Response(serializer.data)
        else:
            # Barcha mahsulotlarni olamiz
            products = Product.objects.all()
            # Ko'p obyekt bo'lgani uchun many=True deb ko'rsatamiz
            serializer = ProductSerializer(products, many=True)
            return Response(serializer.data)

    def post(self, request):
        """
        Yangi mahsulot yaratish uchun POST so'rovi metodi.
        """
        # Mijozdan (Client) kelgan ma'lumotlarni (request.data) serializerga uzatamiz
        serializer = ProductSerializer(data=request.data)

        # Ma'lumotlar to'g'riligini tekshiramiz. Noto'g'ri bo'lsa xatolik (Exception) qaytaradi
        serializer.is_valid(raise_exception=True)

        # Ma'lumotlarni bazaga saqlaymiz
        serializer.save()

        # Saqlangan ma'lumotni JSON ko'rinishida qaytaramiz
        return Response(serializer.data)
```

---

## 3. Function-Based Views (FBV)

Djangoning funksiyalari asosida ishlaydi. `@api_view` dekoratori funksiyaga API ko'rinishida ishlash imkonini beradi.

```python
# API funksiyasini belgilash uchun @api_view dekoratorini import qilamiz
from rest_framework.decorators import api_view
from rest_framework.response import Response

# Model va Serializer importlari
from .models import Product
from .serializers import ProductSerializer


@api_view(['GET'])  # Ushbu funksiya faqat GET so'rovlarini qabul qilishini belgilaymiz
def product_list(request):
    """
    Barcha mahsulotlar ro'yxatini qaytaruvchi oddiy funksiya.
    """
    # Bazadan barcha mahsulotlarni olamiz
    products = Product.objects.all()

    # Ma'lumotlarni ro'yxat ko'rinishida serialize qilamiz
    serializer = ProductSerializer(products, many=True)

    # Javobni JSON ko'rinishida qaytaramiz
    return Response(serializer.data)
```

---

## 4. URL Yo'nalishlari (urlpatterns)

Ilovaning `urls.py` faylida kiritiladigan yo'nalishlar.

### Function-Based Views uchun URL:
```python
from django.urls import path
from .views import product_list

urlpatterns = [
    # Funksiya ko'rinishidagi view to'g'ridan-to'g'ri nomi bilan chaqiriladi
    path('products/', product_list, name='product-list'),
]
```

### Class-Based Views uchun URL:
```python
from django.urls import path
from .views import ProductList  # Yoki ProductListCreate / ProductListRetrieveCreateView

urlpatterns = [
    # Klas ko'rinishidagi view'lar albatta .as_view() metodi bilan chaqirilishi shart
    path('products/', ProductList.as_view(), name='product-list'),
]
```

---

## 5. Flash Sales (Chegirmalar) Funksionali

Elektron tijorat tizimlarida tezkor chegirmalar (Flash Sales) va foydalanuvchilarning mahsulot ko'rish tarixini saqlash mantiqi.

### A. Modellari (`models.py`)

```python
from django.db import models
from django.contrib.auth.models import User
from .models import Product  # Asosiy Product modelini import qilamiz


class FlashSale(models.Model):
    """
    Aksiya/Chegirma haqidagi ma'lumotlarni saqlovchi model.
    """
    # Mahsulot bilan birga-bir (OneToOne) bog'lanish
    product = models.OneToOneField(Product, on_delete=models.CASCADE)

    # Chegirma foizi (masalan: 20 = 20% chegirma)
    discount_percentage = models.PositiveIntegerField()  # e.g., 20 means 20% off

    # Chegirma boshlanish va tugash vaqti
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()


class UserProductView(models.Model):
    """
    Foydalanuvchi qaysi mahsulotni qachon ko'rganligini saqlab boruvchi model.
    """
    # Foydalanuvchi bilan bog'lanish
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    # Mahsulot bilan bog'lanish
    product = models.ForeignKey(Product, on_delete=models.CASCADE)

    # Ko'rilgan vaqt (avtomatik ravishda hozirgi vaqt yoziladi)
    timestamp = models.DateTimeField(auto_now_add=True)
```

### B. Mantiqiy View (`views.py`)

```python
# Zaruriy decorator va javob beruvchi modullarni import qilamiz
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from datetime import datetime, timedelta

# Modellar importi
from .models import Product, UserProductView, FlashSale


@api_view(['GET'])
@permission_classes([])  # Barcha foydalanuvchilar (ruxsati bo'lmaganlar ham) kirishi uchun ochiq
def check_flash_sale(request, product_id):
    """
    Foydalanuvchi ushbu mahsulotni oldin ko'rganmi va yaqin 24 soat ichida 
    ushbu mahsulotga chegirma bormi-yo'qligini tekshiruvchi funksiya.
    """
    try:
        # Kiritilgan product_id bo'yicha mahsulotni bazadan qidiramiz
        product = Product.objects.get(id=product_id)
    except Product.DoesNotExist:
        # Agar mahsulot topilmasa 404 HTTP status bilan xatolik qaytaramiz
        return Response(
            {"error": "Product not found."}, 
            status=status.HTTP_404_NOT_FOUND
        )

    # 1. Foydalanuvchi ushbu mahsulotni oldin ko'rganligini tekshiramiz (True yoki False)
    user_viewed = UserProductView.objects.filter(
        user=request.user, 
        product=product
    ).exists()

    # 2. Mahsulot uchun yaqin 24 soat ichida aksiya bor-yo'qligini tekshiramiz
    upcoming_flash_sale = FlashSale.objects.filter(
        product=product,
        # Boshlanish vaqti hozirgi vaqtdan boshlab keyingi 24 soat oralig'ida bo'lsa
        start_time__lte=datetime.now() + timedelta(hours=24)
    ).first()

    # Agar foydalanuvchi mahsulotni ilgari ko'rgan bo'lsa VA tez orada aksiya kutilayotgan bo'lsa
    if user_viewed and upcoming_flash_sale:
        # Chegirma ma'lumotlarini o'zgaruvchilarga olamiz
        discount = upcoming_flash_sale.discount_percentage
        start_time = upcoming_flash_sale.start_time
        end_time = upcoming_flash_sale.end_time

        # Foydalanuvchiga xabar va chegirma ma'lumotlarini yuboramiz
        return Response({
            "message": f"This product will be on a {discount}% off flash sale!",
            "start_time": start_time,
            "end_time": end_time
        })
    else:
        # Aks holda aksiyalar yo'qligi haqida bildirishnoma beramiz
        return Response({
            "message": "No upcoming flash sales for this product."
        })
```