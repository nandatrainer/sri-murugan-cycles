
import uuid

from django.db import models


def generate_service_token():
    return f"SMC-{uuid.uuid4().hex[:8].upper()}"


class Customer(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    address = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.phone}"


class CycleProduct(models.Model):
    name = models.CharField(max_length=150)
    brand = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class SparePart(models.Model):
    name = models.CharField(max_length=150)
    sku = models.CharField(max_length=30, unique=True)
    quantity = models.PositiveIntegerField(default=0)
    reorder_level = models.PositiveIntegerField(default=5)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name


class ServiceBooking(models.Model):

    # Cycle Information
    cycle_brand = models.CharField(
        max_length=100,
        blank=True
    )

    cycle_model = models.CharField(
        max_length=100,
        blank=True
    )

    cycle_colour = models.CharField(
        max_length=50,
        blank=True
    )

    # Repair Information
    repair_category = models.CharField(
        max_length=50,
        choices=[
            ('GENERAL', 'General Service'),
            ('BRAKE', 'Brake Repair'),
            ('CHAIN', 'Chain Repair'),
            ('TYRE', 'Tyre Repair'),
            ('GEAR', 'Gear Repair'),
            ('OTHER', 'Other'),
        ],
        default='GENERAL'
    )

    inspection_notes = models.TextField(blank=True)

    repair_work_required = models.TextField(blank=True)

    # Financial Information
    estimated_cost = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    advance_paid = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )


    class Status(models.TextChoices):
        BOOKED = "BOOKED", "Booked"
        IN_PROGRESS = "IN_PROGRESS", "In Progress"
        READY = "READY", "Ready for Delivery"
        DELIVERED = "DELIVERED", "Delivered"
        CANCELLED = "CANCELLED", "Cancelled"

    customer = models.ForeignKey(
        Customer,
        on_delete=models.PROTECT,
        related_name="bookings"
    )

    token = models.CharField(
        max_length=20,
        unique=True,
        default=generate_service_token,
        editable=False
    )

    cycle_identifier = models.CharField(max_length=50)
    cycle_details = models.CharField(max_length=150)
    problem = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.BOOKED
    )

    booking_date = models.DateTimeField(auto_now_add=True)
    expected_delivery = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.token} - {self.customer.name}"


class StockTransaction(models.Model):

    class TransactionType(models.TextChoices):
        IN = "IN", "Stock In"
        OUT = "OUT", "Stock Out"

    spare_part = models.ForeignKey(
        SparePart,
        on_delete=models.PROTECT,
        related_name="transactions"
    )

    transaction_type = models.CharField(
        max_length=3,
        choices=TransactionType.choices
    )

    quantity = models.PositiveIntegerField()
    remarks = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.spare_part.name} - {self.transaction_type}"
