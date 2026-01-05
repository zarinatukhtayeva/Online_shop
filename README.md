# MarketPro - Online Shopping Platform

MarketPro — Django 5.1.4 va MySQL asosida yaratilgan, zamonaviy interfeysga ega elektron tijorat platformasi.

## Asosiy Imkoniyatlar

-**Katalog va Qidiruv**: Mahsulotlarni kategoriyalar bo'yicha filtrlash va tezkor qidiruv.
-**Savat va Buyurtma**: Savatni boshqarish va yetkazib berish ma'lumotlari bilan buyurtma berish.
-**To'lov Tizimlari**: Payme, Click, karta va naqd pul orqali to'lovlarni qo'llab-quvvatlash.
-**Foydalanuvchi Kabineti**: Xavfsiz login/registratsiya va sharh qoldirish tizimi.
-**Admin Panel**: Mahsulotlar, buyurtmalar va foydalanuvchilarni to'liq boshqarish.

## Texnologiyalar Steki

- **Backend**: Python, Django 5.1.4
- **Database**: MySQL
- **Frontend**: Tailwind CSS, Font Awesome, HTML
-**Konfiguratsiya**: .env orqali sozlanadigan xavfsizlik va DB sozlamalari.
- **Language**: Python 3.x

**Ilovadan foydalanish**
 - Website: http://127.0.0.1:8000/
 - Admin Panel: http://127.0.0.1:8000/admin/

## Loyiha strukturasi

```
MarketPro/
├── core/                   # Loyiha sozlamalari 
│   ├── settings.py        # Django sozlamalari
│   ├── urls.py            # Asosiy URL konfiguratsiyasi
│   └── wsgi.py
├── MarketPro/             # Asosiy ilova
│   ├── models.py          # Ma'lumotlar bazasi modellari
│   ├── views.py           # View funksiyalari
│   ├── forms.py           # Django forms
│   ├── urls.py            # Ilova URL manzillari
│   ├── admin.py           # Admin paneli sozlamalari
│   └── templates/         # HTML shablonlari
│       └── MarketPro/
│           ├── home.html
│           ├── cart.html
│           ├── checkout.html
│           ├── contact.html
│           ├── faq.html
│           └── ...
├── static/                # Statik fayllar (CSS, JS, rasmlar)
├── media/                 # Media fayllar
├── requirements.txt       # Python kutubxonalari
├── manage.py              # Django boshqaruv skripti
└── .env                   # Muhit o'zgaruvchilari (git-ga qo'shilmaydigan)
```

## Ma'lumotlar Bazasi Modellari

- **Foydalanuvchi** - Mijozlar profili.
- **Category & Mahsulot** - Katalog tuzilmasi.
- **Savat & Buyurtma** - Savdo jarayoni.
- **Tolov** - Tranzaksiyalar tarixi.
- **Sharh** - Mahsulotlar uchun reyting va fikrlar.

## Sahifalar

- **Bosh sahifa** - Tanlangan mahsulotlar bilan asosiy sahifa.
- **Katalog** - Qidiruv va filtrlar bilan barcha mahsulotlar ro'yxati.
- **Mahsulot tafsilotlari** - Alohida mahsulot haqida to'liq ma'lumot.
- **Savat** - Tanlangan mahsulotlarni boshqarish.
- **Checkout** - Buyurtma berish shakli.
- **About** - MarketPro loyihasi haqida ma'lumot.
- **To'lov usullari** - Mavjud to'lov tizimlari haqida ma'lumot.
- **Qaytarish siyosati** - Mahsulotni qaytarish shartlari.
- **FAQ** - Ko'p beriladigan savollarga javoblar.
- **Aloqa** - Bog'lanish ma'lumotlari va aloqa formasi.

## 📞 Aloqa
-**Email**: info@marketpro.uz
-**Telegram**: @marketpro_uz
-**Manzil**: Buxoro shahri, M.Iqbol ko'chasi, 11-uy