from django.contrib import admin
from .models import (Foydalanuvchi, Category, Mahsulot, Savat, Buyurtma, OrderDetails, Tolov, Sharh)

@admin.register(Foydalanuvchi)
class FoydalanuvchiAdmin(admin.ModelAdmin):
    list_display = ('id', 'ism', 'email', 'tel_num', 'akkaunt', 'royxat_muddati')
    list_filter = ('akkaunt', 'royxat_muddati')
    search_fields = ('ism', 'email', 'tel_num')
    ordering = ('-royxat_muddati',)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'nomi')
    search_fields = ('nomi',)


@admin.register(Mahsulot)
class MahsulotAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'nomi', 'narx', 'category',
        'ombordagi_soni', 'qoshilgan_vaqt'
    )
    list_filter = ('category', 'qoshilgan_vaqt')
    search_fields = ('nomi',)
    list_editable = ('narx', 'ombordagi_soni')


@admin.register(Savat)
class SavatAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'product', 'miqdor')
    list_filter = ('user',)


class OrderDetailsInline(admin.TabularInline):
    model = OrderDetails
    extra = 0

@admin.register(Buyurtma)
class BuyurtmaAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'umumiy_narx', 'buyurtma_holati', 'berilgan_vaqt')
    list_filter = ('buyurtma_holati', 'berilgan_vaqt')
    search_fields = ('id', 'user__ism')
    ordering = ('-berilgan_vaqt',)
    inlines = [OrderDetailsInline]
  

@admin.register(OrderDetails)
class OrderDetailsAdmin(admin.ModelAdmin):
    list_display = ('id', 'order', 'product', 'miqdor', 'buyurtmaning_narxi')
    list_filter = ('order',)


@admin.register(Tolov)
class TolovAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'order', 'tolov_turi',
        'summa', 'tolanganlik_haqida', 'tolangan_sana'
    )
    list_filter = ('tolov_turi', 'tolanganlik_haqida')


@admin.register(Sharh)
class SharhAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'user', 'product',
        'ball', 'sharh_vaqti'
    )
    list_filter = ('ball', 'sharh_vaqti')
    search_fields = ('user__ism', 'product__nomi')

