from django.core.management.base import BaseCommand

from coffee.models import Coffee


class Command(BaseCommand):
    help = 'Seeds the default HushBrew coffee menu without deleting existing products.'

    def handle(self, *args, **options):
        coffees = [
            ('Espresso Shot', 2.50, 100, 'Espresso', 'Hot', 'Single shot of rich, concentrated espresso.'),
            ('Cappuccino Classic', 4.50, 80, 'Cappuccino', 'Hot', 'Smooth cappuccino with velvety steamed milk.'),
            ('Latte Vanilla', 4.75, 75, 'Latte', 'Hot', 'Creamy latte with a hint of vanilla flavor.'),
            ('Americano Bold', 3.50, 90, 'Americano', 'Hot', 'Strong Americano with hot water and espresso.'),
            ('Mocha Deluxe', 5.00, 70, 'Mocha', 'Hot', 'Rich mocha with espresso and chocolate.'),
            ('Iced Latte', 4.75, 85, 'Latte', 'Cold', 'Refreshing iced latte perfect for summer days.'),
            ('Cold Brew', 4.00, 95, 'Cold Brew', 'Cold', 'Smooth and mellow cold brew coffee.'),
            ('Frappuccino Berry', 5.25, 60, 'Frappuccino', 'Cold', 'Blended frappuccino with mixed berries.'),
            ('Turkish Coffee', 3.75, 50, 'Turkish Coffee', 'Hot', 'Traditional Turkish coffee prepared in a cezve.'),
            ('Macchiato Perfetto', 4.25, 65, 'Macchiato', 'Hot', 'Espresso marked with a dollop of steamed milk.'),
            ('Black Coffee Premium', 3.00, 110, 'Black Coffee', 'Hot', 'Pure black coffee - nothing but perfection.'),
            ('Affogato Dream', 5.50, 40, 'Affogato', 'Hot', 'Vanilla ice cream topped with hot espresso.'),
        ]

        created_count = 0
        for name, price, quantity, category, temperature, description in coffees:
            _, created = Coffee.objects.get_or_create(
                name=name,
                defaults={
                    'price': price,
                    'quantity': quantity,
                    'category': category,
                    'temperature': temperature,
                    'description': description,
                },
            )
            created_count += int(created)

        self.stdout.write(self.style.SUCCESS(f'Seeded {created_count} coffee items.'))
