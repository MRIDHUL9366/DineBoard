from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from categories.models import Category
from menu.models import MenuItem
from offers.models import Offer
from django.utils import timezone
from datetime import timedelta

User = get_user_model()

CATEGORY_ICONS = {
    'Beverages':              '☕',
    'Salads':                 '🥗',
    'Sandwiches & Burgers':   '🍔',
    'Pasta & Italian':        '🍝',
    'Desserts':               '🍰',
    'Special Offers':         '✨',
}

class Command(BaseCommand):
    help = 'Seeds the database with the new café-style categories, menu items, offers, and accounts.'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding database …')

        # ── 1. Users ──────────────────────────────────────────────────────────
        admin_user, created = User.objects.get_or_create(
            username='admin',
            email='admin@dineboard.com',
            defaults={'role': 'admin', 'is_staff': True, 'is_superuser': True}
        )
        if created:
            admin_user.set_password('adminpassword')
            admin_user.save()
            self.stdout.write(self.style.SUCCESS('Admin created  (admin / adminpassword)'))
        else:
            self.stdout.write('Admin already exists.')

        customer_user, created = User.objects.get_or_create(
            username='customer',
            email='customer@dineboard.com',
            defaults={'role': 'customer'}
        )
        if created:
            customer_user.set_password('customerpassword')
            customer_user.save()
            self.stdout.write(self.style.SUCCESS('Customer created  (customer / customerpassword)'))
        else:
            self.stdout.write('Customer already exists.')

        # ── 2. Categories ─────────────────────────────────────────────────────
        cats = {}
        category_data = [
            ('Beverages',            'Handcrafted hot & cold drinks, specialty coffees, fresh juices and artisan teas.'),
            ('Salads',               'Garden-fresh seasonal salads, grain bowls and nourishing light plates.'),
            ('Sandwiches & Burgers', 'Gourmet pressed sandwiches, smash burgers and artisan wraps.'),
            ('Pasta & Italian',      'Stone-oven baked classics, house-made pastas and authentic Italian mains.'),
            ('Desserts',             'Indulgent patisserie creations, artisan gelatos and signature sweet plates.'),
            ('Special Offers',       'Limited-time chef\'s deals and seasonal promotional favourites.'),
        ]
        for name, desc in category_data:
            cat, _ = Category.objects.get_or_create(name=name, defaults={'description': desc})
            cats[name] = cat
        self.stdout.write(self.style.SUCCESS('Categories seeded.'))

        # ── 3. Menu Items ─────────────────────────────────────────────────────
        items = [
            # ── Beverages
            {
                'name': 'Cold Brew Iced Latte',
                'category': cats['Beverages'],
                'description': 'Slow-steeped 18-hour cold brew espresso poured over oat milk and a generous swirl of house vanilla syrup. Silky, bold and refreshingly smooth.',
                'price': 5.50,
                'is_featured': True,
                'is_available': True,
            },
            {
                'name': 'Ceremonial Matcha Latte',
                'category': cats['Beverages'],
                'description': 'Japanese ceremonial-grade matcha whisked to a fine foam, blended with steamed oat milk and a touch of raw honey. Earthy and naturally energising.',
                'price': 5.90,
                'is_featured': False,
                'is_available': True,
            },
            {
                'name': 'Classic Mint Mojito',
                'category': cats['Beverages'],
                'description': 'Freshly muddled mint leaves, hand-squeezed lime, cane sugar syrup and sparkling water over crushed ice. Crisp, clean and endlessly refreshing.',
                'price': 5.00,
                'is_featured': False,
                'is_available': True,
            },
            {
                'name': 'Fresh Strawberry Smoothie',
                'category': cats['Beverages'],
                'description': 'Blended seasonal strawberries with Greek yoghurt, honey and a splash of cold-pressed apple juice. Thick, fruity and naturally sweet.',
                'price': 6.25,
                'is_featured': False,
                'is_available': True,
            },

            # ── Salads
            {
                'name': 'Grilled Chicken Caesar',
                'category': cats['Salads'],
                'description': 'Romaine hearts, herb-marinated grilled chicken, shaved Parmigiano-Reggiano, house-baked sourdough croutons and a tangy anchovy-free Caesar dressing.',
                'price': 12.50,
                'is_featured': True,
                'is_available': True,
            },
            {
                'name': 'Mediterranean Quinoa Bowl',
                'category': cats['Salads'],
                'description': 'Tri-colour quinoa, roasted cherry tomatoes, kalamata olives, cucumber, pickled red onion and crumbled feta, finished with a lemon-herb vinaigrette.',
                'price': 11.00,
                'is_featured': False,
                'is_available': True,
            },
            {
                'name': 'Warm Halloumi & Fig Salad',
                'category': cats['Salads'],
                'description': 'Pan-seared golden halloumi, sliced fresh figs, rocket, candied walnuts and pomegranate seeds with a balsamic glaze reduction.',
                'price': 13.00,
                'is_featured': False,
                'is_available': True,
            },

            # ── Sandwiches & Burgers
            {
                'name': 'Wagyu Smash Burger',
                'category': cats['Sandwiches & Burgers'],
                'description': 'Double smashed 100g Wagyu patties, melted aged cheddar, house-pickled cucumber, caramelised shallots and smoky chipotle aioli on a toasted brioche bun. Served with shoestring fries.',
                'price': 18.50,
                'is_featured': True,
                'is_available': True,
            },
            {
                'name': 'Truffle Mushroom Melt',
                'category': cats['Sandwiches & Burgers'],
                'description': 'Sautéed wild mushrooms, caramelised onion, truffle oil, melted gruyère and fresh thyme on a toasted sourdough pressed sandwich.',
                'price': 13.00,
                'is_featured': True,
                'is_available': True,
            },
            {
                'name': 'Crispy Chicken BLT',
                'category': cats['Sandwiches & Burgers'],
                'description': 'Buttermilk fried chicken thigh, crispy streaky bacon, heirloom tomato, iceberg lettuce and dill mayo in a toasted ciabatta roll.',
                'price': 14.00,
                'is_featured': False,
                'is_available': True,
            },

            # ── Pasta & Italian
            {
                'name': 'Black Truffle Fettuccine',
                'category': cats['Pasta & Italian'],
                'description': 'House-rolled egg fettuccine tossed in a velvety Parmigiano cream sauce, infused with authentic Italian black truffle oil and sautéed wild mushrooms.',
                'price': 19.00,
                'is_featured': True,
                'is_available': True,
            },
            {
                'name': 'Margherita Napoletana',
                'category': cats['Pasta & Italian'],
                'description': 'Neapolitan thin-crust pizza fired at 450 °C: San Marzano tomato base, fresh buffalo mozzarella, garden basil and extra-virgin olive oil.',
                'price': 15.00,
                'is_featured': False,
                'is_available': True,
            },
            {
                'name': 'Burrata Arrabbiata Penne',
                'category': cats['Pasta & Italian'],
                'description': 'Bronze-die penne in a fiery San Marzano arrabbiata sauce topped with a whole burrata, fresh basil and a drizzle of chilli-infused olive oil.',
                'price': 16.50,
                'is_featured': False,
                'is_available': True,
            },

            # ── Desserts
            {
                'name': 'Chocolate Fondant',
                'category': cats['Desserts'],
                'description': 'Warm Valrhona dark chocolate cake with a molten flowing centre, served alongside a scoop of Madagascan vanilla bean gelato and a raspberry coulis.',
                'price': 9.00,
                'is_featured': True,
                'is_available': True,
            },
            {
                'name': 'Classic Tiramisu',
                'category': cats['Desserts'],
                'description': 'Espresso-soaked savoiardi layered with a mascarpone cream infused with Marsala, dusted with 100% Valrhona cocoa and dark chocolate curls.',
                'price': 8.00,
                'is_featured': False,
                'is_available': True,
            },
            {
                'name': 'Lemon Posset Tart',
                'category': cats['Desserts'],
                'description': 'Buttery shortcrust shell filled with a silky lemon posset cream, topped with Italian meringue torched to a golden finish and candied citrus zest.',
                'price': 8.50,
                'is_featured': False,
                'is_available': True,
            },

            # ── Special Offers
            {
                'name': 'Weekend Brunch Plate',
                'category': cats['Special Offers'],
                'description': 'Chef\'s weekend exclusive — sourdough toast, smashed avocado, two poached eggs, house-smoked salmon and a rocket salad. Available Sat–Sun only.',
                'price': 14.50,
                'is_featured': True,
                'is_available': True,
            },
            {
                'name': 'Two-Course Lunch Deal',
                'category': cats['Special Offers'],
                'description': 'Choose any salad or sandwich and pair it with a dessert of the day at our best lunch value. Changes daily — ask your server.',
                'price': 16.00,
                'is_featured': False,
                'is_available': True,
            },
        ]

        for item_data in items:
            MenuItem.objects.get_or_create(
                name=item_data['name'],
                category=item_data['category'],
                defaults={
                    'description': item_data['description'],
                    'price': item_data['price'],
                    'is_featured': item_data['is_featured'],
                    'is_available': item_data['is_available'],
                }
            )
        self.stdout.write(self.style.SUCCESS(f'{len(items)} menu items seeded.'))

        # ── 4. Offers ─────────────────────────────────────────────────────────
        Offer.objects.get_or_create(
            title='Happy Hour — 20% Off Beverages',
            defaults={
                'description': 'Every weekday 3 pm – 5 pm: enjoy 20% off our full beverages menu. No code needed.',
                'discount_percentage': 20,
                'expiry_date': timezone.now().date() + timedelta(days=14),
                'is_active': True,
            }
        )
        Offer.objects.get_or_create(
            title='Date-Night Pasta Deal',
            defaults={
                'description': 'Order any two pasta dishes and receive a complimentary dessert for two. Available Friday & Saturday evenings.',
                'discount_percentage': 15,
                'expiry_date': timezone.now().date() + timedelta(days=10),
                'is_active': True,
            }
        )
        Offer.objects.get_or_create(
            title='Salad & Smoothie Combo',
            defaults={
                'description': 'Pair any salad with a cold-pressed smoothie or fresh juice and save 10%. Perfect for a light lunch.',
                'discount_percentage': 10,
                'expiry_date': timezone.now().date() + timedelta(days=7),
                'is_active': True,
            }
        )

        self.stdout.write(self.style.SUCCESS('Offers seeded.'))
        self.stdout.write(self.style.SUCCESS('Database seeding completed successfully!'))
