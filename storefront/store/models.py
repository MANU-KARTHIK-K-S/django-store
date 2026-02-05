from django.db import models



class Collection(models.Model):
    title = models.CharField(max_length=255)
    # product = models.ForeignKey(Product,on_delete=models.CASCADE)
    featured_product = models.ForeignKey('Product',on_delete=models.SET_NULL,null=True,related_name='+') 
    # here the '+' means django will not create a reverse rel in the Product class 
    # corresponding to this key


class Product(models.Model):
    # sku = models.CharField(max_length=10,primary_key=True)
    title = models.CharField(max_length=255)
    description = models.TextField()
    unit_price = models.DecimalField(max_digits=6,decimal_places=2)
    slug = models.SlugField(default='-')
    inventory = models.IntegerField()
    last_update = models.DateTimeField(auto_now=True)
    collection = models.ForeignKey(Collection, on_delete=models.PROTECT)
    promotions = models.ManyToManyField('Promotion')

# def get_membership():
#     return {m: MEMBERSHIP[m] for m in MEMBERSHIP}


class Item(models.Model):
    item_name = models.CharField(max_length=255)

    

class Order(models.Model):
    PENDING = 'P'
    PAYMENT = [
        (PENDING,'Pending'),
        ('C','Completed'),
        ('F','Failed')
    ]

    placed_at = models.DateTimeField(auto_now_add=True)
    payment_status = models.CharField(max_length=1,choices=PAYMENT,default=PENDING)
    customer = models.ForeignKey('Customer',on_delete=models.PROTECT)



class OrderItem(models.Model):
    order = models.ForeignKey(Order,on_delete=models.PROTECT)
    product = models.ForeignKey(Product,on_delete=models.PROTECT)
    quantity = models.PositiveSmallIntegerField()
    unit_price = models.DecimalField(max_digits=6, decimal_places=2)

class Cart(models.Model):
    # item = models.ForeignKey(Item,on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)


class CartItem(models.Model):
    cart = models.ForeignKey(Cart,on_delete=models.CASCADE)
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity = models.PositiveSmallIntegerField()



class Customer(models.Model):

    DEFAULT_BRONZE = 'B'
    SILVER = 's'
    GOLD = 'G'

    MEMBERSHIP = [
        (GOLD,"Gold"),
        (SILVER, "Silver"),
        (DEFAULT_BRONZE, "Bronze")
    ]
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=255)
    birth_date = models.DateField(null=True)
    membership = models.CharField(max_length=1, choices=MEMBERSHIP,default=DEFAULT_BRONZE)

    class Meta:
        db_table = 'store_customers'
        indexes = [
            models.Index(fields=['last_name','first_name'])
        ]





class Address(models.Model):
    street = models.CharField(max_length=255)
    city = models.CharField(max_length=255)
    zip_code = models.CharField(max_length=255,null=True)
    # one to one rel eg:
    # customer = models.OneToOneField(Customer,on_delete=models.CASCADE, primary_key = True)
    # one to many rel eg:
    customer = models.ForeignKey(Customer,on_delete=models.CASCADE)

# Many to Many
class Promotion(models.Model):
    description = models.CharField(max_length=255)
    discount = models.FloatField()
    # products field automatically created from Product class if
    # promotions = models.ManyToManyField('Promotion',related_name='products') is set in the 
    # Product class




    



