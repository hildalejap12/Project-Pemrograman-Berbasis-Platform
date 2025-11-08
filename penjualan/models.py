from django.db import models

class Menu(models.Model):
    JENIS_CHOICES = [
        ('biasa', 'Biasa'),
        ('paket', 'Paketan'),
    ]
    nama = models.CharField(max_length=100)
    harga = models.DecimalField(max_digits=10, decimal_places=2)
    jenis = models.CharField(max_length=10, choices=JENIS_CHOICES, default='biasa')
    deskripsi = models.TextField(blank=True, null=True)  # isi paket

    def __str__(self):
        return f"{self.nama} - Rp{self.harga} ({self.get_jenis_display()})"


class Transaksi(models.Model):
    tanggal = models.DateTimeField(auto_now_add=True)
    nama_pembeli = models.CharField(max_length=100)
    total = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.nama_pembeli} - {self.tanggal.strftime('%Y-%m-%d %H:%M')}"


class DetailTransaksi(models.Model):
    transaksi = models.ForeignKey(Transaksi, on_delete=models.CASCADE, related_name='details')
    menu = models.ForeignKey(Menu, on_delete=models.CASCADE)
    jumlah = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.menu.nama} x{self.jumlah} (Transaksi {self.transaksi.id})"
