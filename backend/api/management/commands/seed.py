import os
import textwrap
from datetime import date, timedelta
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from django.conf import settings
from django.core.management.base import BaseCommand
from api.models import Category, Manufacturer, Product, Client, Order, OrderItem, Supplier, Supply

CATEGORY_COLORS = {
    'Бинты': ('#E3F2FD', '#1565C0'),
    'Пластыри': ('#FFF3E0', '#E65100'),
    'Антисептики': ('#E8F5E9', '#2E7D32'),
    'Салфетки медицинские': ('#F3E5F5', '#7B1FA2'),
    'Вата и ватные изделия': ('#FBE9E7', '#BF360C'),
}

IMG_WIDTH, IMG_HEIGHT = 400, 300


def get_font(size):
    for path in [
        'C:/Windows/Fonts/arial.ttf',
        'C:/Windows/Fonts/segoeui.ttf',
        '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
        '/System/Library/Fonts/Helvetica.ttc',
    ]:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def draw_cross(draw, cx, cy, size, color):
    t = size // 5
    draw.rectangle([cx - t, cy - size, cx + t, cy + size], fill=color)
    draw.rectangle([cx - size, cy - t, cx + size, cy + t], fill=color)


def generate_product_image(product_name, category_name, filename):
    bg_color, accent = CATEGORY_COLORS.get(category_name, ('#F5F5F5', '#424242'))
    img = Image.new('RGB', (IMG_WIDTH, IMG_HEIGHT), bg_color)
    draw = ImageDraw.Draw(img)

    cross_color = accent + '30'
    try:
        r, g, b = int(accent[1:3], 16), int(accent[3:5], 16), int(accent[5:7], 16)
        light = '#{:02x}{:02x}{:02x}'.format(
            min(255, r + 180), min(255, g + 180), min(255, b + 180)
        )
    except (ValueError, IndexError):
        light = '#E0E0E0'

    draw_cross(draw, IMG_WIDTH // 2, 100, 50, light)

    font_cat = get_font(18)
    font_name = get_font(20)

    draw.text((IMG_WIDTH // 2, 40), category_name, fill=accent, font=font_cat, anchor='mm')

    lines = textwrap.wrap(product_name, width=28)
    y = 180
    for line in lines[:3]:
        draw.text((IMG_WIDTH // 2, y), line, fill='#333333', font=font_name, anchor='mm')
        y += 28

    draw.rectangle([0, IMG_HEIGHT - 6, IMG_WIDTH, IMG_HEIGHT], fill=accent)

    media_dir = Path(settings.MEDIA_ROOT) / 'images'
    media_dir.mkdir(parents=True, exist_ok=True)
    filepath = media_dir / filename
    img.save(filepath, 'PNG')
    return f'images/{filename}'


class Command(BaseCommand):
    help = 'Заполняет базу данных тестовыми данными'

    def handle(self, *args, **options):
        self.stdout.write('Очистка базы данных...')
        OrderItem.objects.all().delete()
        Order.objects.all().delete()
        Supply.objects.all().delete()
        Product.objects.all().delete()
        Client.objects.all().delete()
        Supplier.objects.all().delete()
        Manufacturer.objects.all().delete()
        Category.objects.all().delete()

        self.stdout.write('Создание категорий...')
        categories = {}
        for name in ['Бинты', 'Пластыри', 'Антисептики', 'Салфетки медицинские', 'Вата и ватные изделия']:
            categories[name] = Category.objects.create(name=name)

        self.stdout.write('Создание производителей...')
        manufacturers = {}
        for company, country in [
            ('Hartmann', 'Германия'),
            ('3M', 'США'),
            ('Лейко', 'Россия'),
            ('Smith & Nephew', 'Великобритания'),
            ('Медлайн', 'Россия'),
        ]:
            manufacturers[company] = Manufacturer.objects.create(company_name=company, country=country)

        self.stdout.write('Создание товаров и изображений...')
        today = date.today()
        products_data = [
            ('Бинт марлевый стерильный 5м x 10см', 45.00, 200, 'Бинты', 'Hartmann', True,
             'Стерильный марлевый бинт для перевязки ран и фиксации повязок.'),
            ('Бинт марлевый нестерильный 7м x 14см', 35.00, 350, 'Бинты', 'Медлайн', False,
             'Нестерильный бинт для фиксирующих повязок.'),
            ('Бинт эластичный компрессионный 3м x 8см', 120.00, 150, 'Бинты', 'Hartmann', False,
             'Эластичный бинт для компрессионной терапии и фиксации суставов.'),
            ('Бинт трубчатый сетчатый №3', 85.00, 90, 'Бинты', 'Лейко', False,
             'Трубчатый сетчатый бинт для фиксации повязок на конечностях.'),
            ('Пластырь бактерицидный 7.2x1.9см (10 шт)', 55.00, 400, 'Пластыри', '3M', True,
             'Бактерицидный пластырь с хлоргексидином для мелких ран и порезов.'),
            ('Пластырь фиксирующий рулонный 2.5см x 5м', 90.00, 250, 'Пластыри', 'Лейко', False,
             'Гипоаллергенный фиксирующий пластырь на тканевой основе.'),
            ('Пластырь водостойкий 2.5x7.2см (20 шт)', 110.00, 180, 'Пластыри', '3M', True,
             'Водостойкий пластырь, не теряет клейкость при контакте с водой.'),
            ('Хлоргексидин 0.05% раствор 100мл', 25.00, 500, 'Антисептики', 'Медлайн', True,
             'Антисептический раствор для обработки ран и слизистых оболочек.'),
            ('Перекись водорода 3% 100мл', 15.00, 600, 'Антисептики', 'Медлайн', True,
             'Раствор для промывания и дезинфекции ран.'),
            ('Мирамистин 0.01% раствор 150мл', 280.00, 120, 'Антисептики', 'Медлайн', True,
             'Антисептик широкого спектра действия.'),
            ('Йод раствор спиртовой 5% 25мл', 35.00, 300, 'Антисептики', 'Медлайн', True,
             'Спиртовой раствор йода для обработки краёв ран.'),
            ('Салфетка марлевая стерильная 16x14см (10 шт)', 40.00, 250, 'Салфетки медицинские', 'Hartmann', True,
             'Стерильные марлевые салфетки для обработки ран.'),
            ('Салфетка спиртовая антисептическая (50 шт)', 95.00, 300, 'Салфетки медицинские', '3M', True,
             'Одноразовые спиртовые салфетки для дезинфекции кожи.'),
            ('Салфетка атравматическая с парафином 10x10см', 65.00, 100, 'Салфетки медицинские', 'Smith & Nephew', True,
             'Атравматическая повязка, не прилипает к ране.'),
            ('Вата медицинская хирургическая 250г', 80.00, 200, 'Вата и ватные изделия', 'Медлайн', True,
             'Хирургическая хлопковая вата для перевязок.'),
            ('Ватные палочки стерильные (100 шт)', 50.00, 350, 'Вата и ватные изделия', 'Лейко', True,
             'Стерильные ватные палочки для обработки ран.'),
            ('Ватные диски (120 шт)', 70.00, 400, 'Вата и ватные изделия', 'Лейко', False,
             'Ватные диски для нанесения антисептиков.'),
        ]

        products = []
        for i, (name, price, stock, cat, manuf, sterile, desc) in enumerate(products_data):
            filename = f'product_{i + 1}.png'
            image_path = generate_product_image(name, cat, filename)
            self.stdout.write(f'  Изображение: {filename}')

            p = Product.objects.create(
                name=name,
                price=price,
                stock=stock,
                expiry_date=today + timedelta(days=365),
                is_sterile=sterile,
                description=desc,
                category=categories[cat],
                manufacturer=manufacturers[manuf],
                image=image_path,
            )
            products.append(p)

        self.stdout.write('Создание поставщиков...')
        suppliers_data = [
            ('МедОпт', '+7 (495) 111-22-33', 'Козлов Андрей Сергеевич'),
            ('ФармаСнаб', '+7 (812) 444-55-66', 'Новикова Елена Павловна'),
            ('МедТрейд', '+7 (343) 777-88-99', 'Сидоров Пётр Иванович'),
        ]
        suppliers = []
        for company, phone, contact in suppliers_data:
            s = Supplier.objects.create(company_name=company, phone=phone, contact_person=contact)
            suppliers.append(s)

        self.stdout.write('Создание поставок...')
        for i, product in enumerate(products[:6]):
            Supply.objects.create(
                receipt_date=today - timedelta(days=30 + i * 5),
                quantity=100 + i * 20,
                purchase_price=float(product.price) * 0.6,
                supplier=suppliers[i % len(suppliers)],
                product=product,
            )

        self.stdout.write('Создание клиентов...')
        clients_data = [
            ('Иванов Иван Иванович', '+7 (900) 123-45-67', 'ivanov@mail.ru', 'г. Москва, ул. Ленина, д. 10, кв. 5'),
            ('Петрова Анна Михайловна', '+7 (901) 234-56-78', 'petrova@mail.ru', 'г. Санкт-Петербург, пр. Невский, д. 50, кв. 12'),
            ('Сидоров Алексей Петрович', '+7 (902) 345-67-89', 'sidorov@mail.ru', 'г. Екатеринбург, ул. Мира, д. 7, кв. 3'),
        ]
        clients = []
        for name, phone, email, address in clients_data:
            c = Client.objects.create(full_name=name, phone=phone, email=email, delivery_address=address)
            clients.append(c)

        self.stdout.write('Создание заказов...')
        order1 = Order.objects.create(client=clients[0], status='Доставлен', total_amount=0)
        items1 = [
            OrderItem.objects.create(order=order1, product=products[0], quantity=3, price_at_sale=products[0].price),
            OrderItem.objects.create(order=order1, product=products[7], quantity=2, price_at_sale=products[7].price),
        ]
        order1.total_amount = sum(i.price_at_sale * i.quantity for i in items1)
        order1.save()

        order2 = Order.objects.create(client=clients[1], status='Оплачен', total_amount=0)
        items2 = [
            OrderItem.objects.create(order=order2, product=products[4], quantity=5, price_at_sale=products[4].price),
            OrderItem.objects.create(order=order2, product=products[9], quantity=1, price_at_sale=products[9].price),
            OrderItem.objects.create(order=order2, product=products[14], quantity=2, price_at_sale=products[14].price),
        ]
        order2.total_amount = sum(i.price_at_sale * i.quantity for i in items2)
        order2.save()

        order3 = Order.objects.create(client=clients[2], status='В обработке', total_amount=0)
        items3 = [
            OrderItem.objects.create(order=order3, product=products[11], quantity=4, price_at_sale=products[11].price),
            OrderItem.objects.create(order=order3, product=products[2], quantity=1, price_at_sale=products[2].price),
        ]
        order3.total_amount = sum(i.price_at_sale * i.quantity for i in items3)
        order3.save()

        self.stdout.write(self.style.SUCCESS(
            f'Готово! Создано: {Category.objects.count()} категорий, '
            f'{Product.objects.count()} товаров, {Client.objects.count()} клиентов, '
            f'{Order.objects.count()} заказов, {Supplier.objects.count()} поставщиков, '
            f'{Supply.objects.count()} поставок'
        ))
