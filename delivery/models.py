from django.db import models

# Create your models here.
class Customer(models.Model):
          username = models.CharField(max_length=25)
          password = models.CharField(max_length=25)
          email = models.CharField(max_length=25)
          mobile = models.CharField(max_length=10)
          address = models.CharField(max_length=50)

class Restaurant(models.Model):
          name = models.CharField(max_length=25)
          picture = models.URLField(max_length=500,default='https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTmD3T8Nt86giuh07o5vZLEqvY1jJm1z0CK4A&s')
          cuisine = models.CharField(max_length=250)
          rating = models.FloatField()


class Item(models.Model):
    restaurant = models.ForeignKey(Restaurant, on_delete = models.CASCADE, related_name = "items")
    name = models.CharField(max_length = 20)
    description = models.CharField(max_length = 200)
    price = models.FloatField()
    vegeterian = models.BooleanField(default=False)
    picture = models.URLField(max_length = 400, default='https://www.indiafilings.com/learn/wp-content/uploads/2024/08/How-to-Start-Food-Business.jpg')


class Cart(models.Model):
    customer = models.ForeignKey(Customer, on_delete = models.CASCADE, related_name = "cart")
    items = models.ManyToManyField("Item", related_name = "carts")

    def total_price(self):
           return sum(item.price for item in self.items.all())