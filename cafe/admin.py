from django.contrib.admin import AdminSite
from django.db.models import Count, Sum


class HushBrewAdminSite(AdminSite):
    site_header = 'Hush Brew Administration'
    site_title = 'Hush Brew Admin'
    index_title = 'Operations Dashboard'
    index_template = 'admin/dashboard.html'

    def index(self, request, extra_context=None):
        from django.contrib.auth.models import User
        from coffee.models import CartItem, Coffee, Order

        extra_context = extra_context or {}
        extra_context.update({
            'dashboard_total_orders': Order.objects.count(),
            'dashboard_placed_orders': Order.objects.filter(status='placed').count(),
            'dashboard_preparing_orders': Order.objects.filter(status='preparing').count(),
            'dashboard_ready_orders': Order.objects.filter(status='ready').count(),
            'dashboard_completed_orders': Order.objects.filter(status='completed').count(),
            'dashboard_paid_orders': Order.objects.filter(payment_status='paid').count(),
            'dashboard_pending_payments': Order.objects.filter(payment_status='pending').count(),
            'dashboard_revenue': Order.objects.filter(payment_status='paid').aggregate(total=Sum('total_price'))['total'] or 0,
            'dashboard_coffee_count': Coffee.objects.count(),
            'dashboard_customer_count': User.objects.filter(is_superuser=False).count(),
            'dashboard_cart_count': CartItem.objects.aggregate(total=Sum('quantity'))['total'] or 0,
            'dashboard_recent_orders': Order.objects.select_related('user').prefetch_related('items__product').order_by('-created_at')[:8],
        })
        return super().index(request, extra_context)


hushbrew_admin_site = HushBrewAdminSite(name='hushbrew-admin')
