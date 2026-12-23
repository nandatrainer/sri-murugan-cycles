
from django import forms
from .models import ServiceBooking


class ServiceBookingForm(forms.Form):

    # Customer Information
    customer_name = forms.CharField(max_length=100)
    phone = forms.CharField(max_length=15)
    address = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'rows': 2})
    )

    # Cycle Information
    cycle_identifier = forms.CharField(max_length=50)
    cycle_details = forms.CharField(max_length=150)
    cycle_brand = forms.CharField(max_length=100, required=False)
    cycle_model = forms.CharField(max_length=100, required=False)
    cycle_colour = forms.CharField(max_length=50, required=False)

    # Repair Information
    repair_category = forms.ChoiceField(
        choices=ServiceBooking._meta.get_field(
            'repair_category'
        ).choices
    )

    problem = forms.CharField(
        widget=forms.Textarea(attrs={'rows': 3})
    )

    inspection_notes = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'rows': 2})
    )

    repair_work_required = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'rows': 2})
    )

    # Payment Information
    estimated_cost = forms.DecimalField(
        max_digits=10,
        decimal_places=2,
        required=False,
        initial=0
    )

    advance_paid = forms.DecimalField(
        max_digits=10,
        decimal_places=2,
        required=False,
        initial=0
    )

    expected_delivery = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'type': 'date'})
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            if isinstance(field.widget, forms.Select):
                field.widget.attrs.update({
                    'class': 'form-select'
                })
            else:
                field.widget.attrs.update({
                    'class': 'form-control'
                })
