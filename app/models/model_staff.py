from django.db import *

from ..models import *

class Regiom(models.Model):
    title = models.CharField(max_length=255 , unique=True   )

    def __str__(self):
        return self.title
    


class Organization(models.Model):
    region = models.ForeignKey(Regiom , on_delete=models.CASCADE )
    title = models.CharField(max_length=255 , unique=True   )


    def __str__(self):
        return self.title
    


# Xodimlarning datalarini  saqlash uchun yuqoridagi Course va Departments modellari Woker boglangan 

class ManagerOrganization(BaseModel):
    user = models.OneToOneField(User , on_delete=models.CASCADE )
    organization = models.ForeignKey(Organization , on_delete=models.CASCADE )
    phone = models.CharField(max_length=15 ,  blank=True, null=True)
    descriptions = models.CharField(max_length=500 , blank=True, null=True)

    def __str__(self):
        return self.user.username
    

    