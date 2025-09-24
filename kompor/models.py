from django.db import models

class Hutang(models.Model):
    SUMBER_CHOICES = [
        ("SP_LATER", "Shopee Later"),
        ("SEABANK", "Seabank Pinjam"),
        ("LAINNYA", "Lainnya"),
    ]
    sumber = models.CharField(max_length=50, choices=SUMBER_CHOICES)
    jumlah = models.DecimalField(max_digits=15, decimal_places=2)
    tanggal = models.DateField(auto_now_add=True)
    keterangan = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.sumber} - {self.jumlah}"


class Pendapatan(models.Model):
    SUMBER_CHOICES = [
        ("GAJI", "Gaji"),
        ("BONUS", "Bonus"),
        ("LAINNYA", "Lainnya"),
    ]
    sumber = models.CharField(max_length=50, choices=SUMBER_CHOICES)
    jumlah = models.DecimalField(max_digits=15, decimal_places=2)
    tanggal = models.DateField(auto_now_add=True)
    keterangan = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.sumber} - {self.jumlah}"


class Pengeluaran(models.Model):
    KATEGORI_CHOICES = [
        ("MAKAN", "Makanan"),
        ("KEBUTUHAN", "Kebutuhan"),
        ("LAINNYA", "Lainnya"),
    ]
    kategori = models.CharField(max_length=50, choices=KATEGORI_CHOICES)
    jumlah = models.DecimalField(max_digits=15, decimal_places=2)
    tanggal = models.DateField(auto_now_add=True)
    keterangan = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.kategori} - {self.jumlah}"
