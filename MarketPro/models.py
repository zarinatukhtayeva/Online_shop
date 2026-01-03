from django.db import models
from django.core.validators import MinLengthValidator, RegexValidator
from django.contrib.auth.models import User

class Foydalanuvchi(models.Model):
    AKKAUNT_TURLARI = [('admin', 'Admin'), ('user', 'User')]
    ism = models.CharField(max_length=50, null=True, blank=True)
    familiya = models.CharField(max_length=50, null=True, blank=True)
    email = models.EmailField(max_length=100, unique=True, null=True)
    tel_num = models.CharField(
        max_length=17, 
        unique=True, 
        null=True,
        validators=[RegexValidator(regex=r'^\+998\d{9}$', message="Format: +998XXXXXXXXX")]
    )
    parol = models.CharField(max_length=128, validators=[MinLengthValidator(8)])
    akkaunt = models.CharField(max_length=10, choices=AKKAUNT_TURLARI, default='user')
    royxat_muddati = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.ism} {self.familiya}"

class Category(models.Model):
    nomi = models.CharField(max_length=150)
    def __str__(self): return self.nomi

class Mahsulot(models.Model):
    nomi = models.CharField(max_length=150)
    narx = models.DecimalField(max_digits=12, decimal_places=2)
    mahsulot_haqida = models.TextField(blank=True, null=True)
    rasm_url = models.ImageField(upload_to='products/', blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='mahsulotlar')
    ombordagi_soni = models.IntegerField(default=0)
    qoshilgan_vaqt = models.DateTimeField(auto_now_add=True)

    def __str__(self): return self.nomi

class Savat(models.Model):
    user = models.ForeignKey(Foydalanuvchi, on_delete=models.CASCADE, related_name='savatlar')
    product = models.ForeignKey(Mahsulot, on_delete=models.CASCADE)
    miqdor = models.IntegerField(default=1)

    def __str__(self): return f"{self.user} - {self.product}"

    @property
    def jami_narx(self):
        return self.product.narx * self.miqdor

class Buyurtma(models.Model):
    BUYURTMA_HOLATI = [
        ('Pending', 'Kutilmoqda'), ('Paid', 'To‘landi'), 
        ('Shipped', 'Yo‘lda'), ('Delivered', 'Yetkazildi'), ('Cancelled', 'Bekor qilindi'),
    ]
    user = models.ForeignKey(Foydalanuvchi, on_delete=models.CASCADE)
    ism = models.CharField(max_length=100, default='Noma’lum')
    familiya = models.CharField(max_length=100, default='Noma’lum')
    manzil = models.TextField(default='Manzil kiritilmagan')
    telefon = models.CharField(max_length=20, default='')
    umumiy_narx = models.DecimalField(max_digits=12, decimal_places=2)
    buyurtma_holati = models.CharField(max_length=10, choices=BUYURTMA_HOLATI, default='Pending')
    berilgan_vaqt = models.DateTimeField(auto_now_add=True)

    def __str__(self): return f"Buyurtma #{self.id} - {self.ism}"

class OrderDetails(models.Model):
    order = models.ForeignKey(Buyurtma, on_delete=models.CASCADE, related_name='order_items')
    product = models.ForeignKey(Mahsulot, on_delete=models.CASCADE)
    miqdor = models.PositiveIntegerField(default=1)
    buyurtmaning_narxi = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self): return f"{self.order} - {self.product.nomi}"

class Tolov(models.Model):
    TOLOV_TURI = [('Payme', 'Payme'), ('Click', 'Click'), ('Cash', 'Cash'), ('Karta', 'Karta')]
    TOLOV_HOLATI = [('Successful', 'Successful'), ('Failed', 'Failed')]
    order = models.ForeignKey(Buyurtma, on_delete=models.CASCADE, related_name='tolovlar')
    tolov_turi = models.CharField(max_length=10, choices=TOLOV_TURI, default='Karta')
    summa = models.DecimalField(max_digits=12, decimal_places=2)
    tolangan_sana = models.DateTimeField(auto_now_add=True)
    tolanganlik_haqida = models.CharField(max_length=10, choices=TOLOV_HOLATI, default='Successful')

class Sharh(models.Model):
    BALL_CHOICES = [(str(i), str(i)) for i in range(1, 6)]
    user = models.ForeignKey(Foydalanuvchi, on_delete=models.CASCADE, related_name='sharhlar')
    product = models.ForeignKey(Mahsulot, on_delete=models.CASCADE, related_name='sharhlar')
    ball = models.CharField(max_length=1, choices=BALL_CHOICES)
    foydalanuvchi_sharhi = models.TextField(blank=True, null=True)
    sharh_vaqti = models.DateTimeField(auto_now_add=True)


