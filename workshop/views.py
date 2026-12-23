
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.db.models import Count

from .models import ServiceBooking
from .models import Customer, ServiceBooking
from .forms import ServiceBookingForm

@login_required
def dashboard(request):

    today = timezone.localdate()

    bookings = ServiceBooking.objects.all()

    today_bookings = bookings.filter(
        booking_date__date=today
    ).count()

    booked = bookings.filter(
        status='BOOKED'
    ).count()

    in_progress = bookings.filter(
        status='IN_PROGRESS'
    ).count()

    ready = bookings.filter(
        status='READY'
    ).count()

    recent_bookings = (
        bookings
        .select_related('customer')
        .order_by('-booking_date')[:10]
    )

    context = {
        'today_bookings': today_bookings,
        'booked': booked,
        'in_progress': in_progress,
        'ready': ready,
        'recent_bookings': recent_bookings,
    }

    return render(
        request,
        'workshop/dashboard.html',
        context
    )

@login_required
def create_booking(request):

    if request.method == 'POST':
        form = ServiceBookingForm(request.POST)

        if form.is_valid():

            data = form.cleaned_data

            # Find existing customer by phone
            customer = Customer.objects.filter(
                phone=data['phone']
            ).first()

            # Create customer if not found
            if customer is None:
                customer = Customer.objects.create(
                    name=data['customer_name'],
                    phone=data['phone'],
                    address=data['address']
                )

            # Check for duplicate active booking
            active_statuses = [
                'BOOKED',
                'IN_PROGRESS',
                'READY'
            ]

            duplicate = ServiceBooking.objects.filter(
                customer=customer,
                cycle_identifier__iexact=data['cycle_identifier'],
                status__in=active_statuses
            ).exists()

            if duplicate:

                form.add_error(
                    'cycle_identifier',
                    'This cycle already has an active repair booking.'
                )

            else:

                booking = ServiceBooking.objects.create(
                    customer=customer,
                    cycle_identifier=data['cycle_identifier'],
                    cycle_details=data['cycle_details'],
                    cycle_brand=data['cycle_brand'],
                    cycle_model=data['cycle_model'],
                    cycle_colour=data['cycle_colour'],
                    repair_category=data['repair_category'],
                    problem=data['problem'],
                    inspection_notes=data['inspection_notes'],
                    repair_work_required=data['repair_work_required'],
                    estimated_cost=data['estimated_cost'] or 0,
                    advance_paid=data['advance_paid'] or 0,
                    expected_delivery=data['expected_delivery']
                )

                return render(
                    request,
                    'workshop/booking_success.html',
                    {'booking': booking}
                )

    else:
        form = ServiceBookingForm()

    return render(
        request,
        'workshop/create_booking.html',
        {'form': form}
    )
