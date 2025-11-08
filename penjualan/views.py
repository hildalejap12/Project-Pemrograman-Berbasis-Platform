from django.shortcuts import render, redirect, get_object_or_404
from .models import Menu, Transaksi, DetailTransaksi
from django.utils import timezone
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import authenticate, login
from django.contrib import messages 
from django.utils.timezone import localtime

# CEK ROLE
def is_admin(user):
    return user.is_superuser

def is_kasir(user):
    return user.is_staff and not user.is_superuser

# DASHBOARD
@login_required
def dashboard(request):
    transaksi = Transaksi.objects.all().order_by('-tanggal')
    return render(request, 'penjualan/dashboard.html', {'transaksi': transaksi})

# TAMBAH TRANSAKSI
@login_required
def tambah_transaksi(request):
    menu_list = Menu.objects.all()

    if request.method == 'POST':
        nama = request.POST['nama_pembeli']
        menu_id = request.POST['menu']
        jumlah = int(request.POST['jumlah'])

        menu = get_object_or_404(Menu, id=menu_id)
        total = menu.harga * jumlah

        transaksi = Transaksi.objects.create(
            nama_pembeli=nama,
            total=total,
            tanggal=timezone.now()
        )

        DetailTransaksi.objects.create(
            transaksi=transaksi,
            menu=menu,
            jumlah=jumlah
        )

        messages.success(request, "Transaksi berhasil disimpan!")
        return redirect('tambah_transaksi')

    return render(request, 'penjualan/tambah_transaksi.html', {
        'menu_list': menu_list
    })

# RIWAYAT PESANAN
@login_required
def riwayat_pesanan(request):
    transaksi = Transaksi.objects.prefetch_related('details__menu').order_by('-tanggal')
    return render(request, 'penjualan/riwayat_pesanan.html', {
        'transaksi': transaksi
    })

# CETAK STRUK
@login_required
def cetak_struk(request, transaksi_id):
    transaksi = get_object_or_404(Transaksi, id=transaksi_id)
    details = transaksi.details.all()
    return render(request, 'penjualan/cetak_struk.html', {
        'transaksi': transaksi,
        'details': details,
        'tanggal': localtime(transaksi.tanggal),
    })

# CETAK SEMUA RIWAYAT
@login_required
def cetak_semua_riwayat(request):
    transaksi = Transaksi.objects.prefetch_related('details__menu').order_by('-tanggal')
    return render(request, 'penjualan/cetak_riwayat.html', {
        'transaksi': transaksi
    })

# KELOLA MENU
@login_required
@user_passes_test(is_admin)
def kelola_menu(request):
    menu_list = Menu.objects.all()
    if request.method == 'POST':
        nama = request.POST['nama_menu']
        deskripsi = request.POST['deskripsi']
        harga = request.POST['harga']
        Menu.objects.create(nama=nama, deskripsi=deskripsi, harga=harga)
        messages.success(request, "Menu berhasil ditambahkan!")
        return redirect('kelola_menu')
    return render(request, 'penjualan/kelola_menu.html', {'menu_list': menu_list})

# EDIT MENU
@login_required
@user_passes_test(is_admin)
def edit_menu(request, menu_id):
    menu = get_object_or_404(Menu, id=menu_id)
    if request.method == 'POST':
        menu.nama = request.POST['nama_menu']
        menu.deskripsi = request.POST['deskripsi']
        menu.harga = request.POST['harga']
        menu.save()
        messages.success(request, 'Menu berhasil diperbarui.')
        return redirect('kelola_menu')
    return render(request, 'penjualan/edit_menu.html', {'menu': menu})

# HAPUS MENU
@login_required
@user_passes_test(is_admin)
def hapus_menu(request, menu_id):
    menu = get_object_or_404(Menu, id=menu_id)
    menu.delete()
    messages.success(request, 'Menu berhasil dihapus.')
    return redirect('kelola_menu')

# EDIT TRANSAKSI
@login_required
def edit_transaksi(request, id):
    transaksi = get_object_or_404(Transaksi, id=id)
    menu_list = Menu.objects.all()
    detail = transaksi.details.first()

    if request.method == 'POST':
        nama = request.POST['nama_pembeli']
        menu_id = request.POST['menu']
        jumlah = int(request.POST['jumlah'])
        menu = Menu.objects.get(id=menu_id)
        total = menu.harga * jumlah

        transaksi.nama_pembeli = nama
        transaksi.total = total
        transaksi.save()

        detail.menu = menu
        detail.jumlah = jumlah
        detail.save()

        messages.success(request, "Transaksi berhasil diperbarui!")
        return redirect('riwayat_pesanan')

    return render(request, 'penjualan/edit_transaksi.html', {
        'transaksi': transaksi,
        'menu': menu_list,
        'detail': detail
    })

# HAPUS TRANSAKSI
@login_required
def hapus_transaksi(request, id):
    transaksi = get_object_or_404(Transaksi, id=id)
    transaksi.delete()
    messages.success(request, "Transaksi berhasil dihapus.")
    return redirect('riwayat_pesanan')

# LOGIN
def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'penjualan/login.html', {'form': {'errors': True}})
    return render(request, 'penjualan/login.html')
