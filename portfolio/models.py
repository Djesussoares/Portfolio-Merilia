
from django.db import models

# 1. Dadus perfil pesoál
class Profile(models.Model):
    naran = models.CharField(max_length=150)
    profisaun = models.CharField(max_length=150)
    introdusaun = models.TextField()
    biografia = models.TextField()
    email = models.EmailField()
    telefone = models.CharField(max_length=30)
    foto = models.ImageField(upload_to='perfil/', blank=True, null=True)

    def __str__(self):
        return self.naran


# 2. Dadus edukasaun
class Education(models.Model):
    instituisaun = models.CharField(max_length=150)
    nivel = models.CharField(max_length=100)
    tinan_hahu = models.IntegerField()
    tinan_remata = models.IntegerField()

    def __str__(self):
        return self.instituisaun


# 3. Dadus habilidade
class Skill(models.Model):
    naran = models.CharField(max_length=100)
    nivel = models.IntegerField(default=50)

    def __str__(self):
        return self.naran


# 4. Dadus projetu
class Project(models.Model):
    naran = models.CharField(max_length=150)
    deskrisaun = models.TextField()
    teknolojia = models.CharField(max_length=150)
    link = models.URLField(blank=True)

    def __str__(self):
        return self.naran


# 5. Dadus esperiénsia
class Experience(models.Model):
    instituisaun = models.CharField(max_length=150)
    kargu = models.CharField(max_length=100)
    deskrisaun = models.TextField()

    def __str__(self):
        return self.kargu


# 6. Dadus mensajen kontaktu
class ContactMessage(models.Model):
    naran = models.CharField(max_length=100)
    email = models.EmailField()
    assuntu = models.CharField(max_length=150)
    mensajen = models.TextField()

    def __str__(self):
        return self.naran
