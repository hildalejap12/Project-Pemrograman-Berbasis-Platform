from django.contrib import admin
from django.urls import path
from penjualan import views
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.dashboard, name='dashboard'),
    path('tambah/', views.tambah_transaksi, name='tambah_transaksi'),
    path('riwayat/', views.riwayat_pesanan, name='riwayat_pesanan'),
    path('edit/<int:id>/', views.edit_transaksi, name='edit_transaksi'),
    path('hapus/<int:id>/', views.hapus_transaksi, name='hapus_transaksi'),
    path('cetak/<int:transaksi_id>/', views.cetak_struk, name='cetak_struk'),
    path('cetak-riwayat/', views.cetak_semua_riwayat, name='cetak_riwayat'),  # sudah diganti benar
    path('menu/edit/<int:menu_id>/', views.edit_menu, name='edit_menu'),
    path('menu/hapus/<int:menu_id>/', views.hapus_menu, name='hapus_menu'),
    path('kelola/', views.kelola_menu, name='kelola_menu'),
    path('login/', views.login_view, name='login'),
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
]
