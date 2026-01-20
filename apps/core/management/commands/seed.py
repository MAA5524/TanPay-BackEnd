"""
TanPay Database Seeder

Generate fake test data for TanPay project.

Usage:

python manage.py seed
python manage.py seed --users=20 --companies=5
python manage.py seed --reset

Default credentials for generated users:
password: 123456
"""
from django.conf import settings
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from faker import Faker
import random

from apps.companies.models import Company, Employee
from apps.shops.models import Shop, Product, CompanyShopContract
from apps.wallet.models import Wallet, Transaction
from apps.orders.models import Order, OrderItem

User = get_user_model()
fake = Faker("fa_IR")


class Command(BaseCommand):
    help = "Seed database with fake data"

    def add_arguments(self, parser):
        parser.add_argument('--users', type=int, default=10)
        parser.add_argument('--companies', type=int, default=5)
        parser.add_argument('--shops', type=int, default=5)
        parser.add_argument('--orders', type=int, default=20)
        parser.add_argument('--reset', action='store_true')
        parser.add_argument('--clear', action='store_true')


    def handle(self, *args, **options):
        if not settings.DEBUG:
            self.stdout.write(
                self.style.ERROR("Seeder commands are disabled in PRODUCTION!")
            )
            return

        if options['reset']:
            self.reset_database()
        
        if options.get('clear'):
            self.clear_db()
            return

        self.stdout.write("Starting seeding process...")

        self.create_users(options['users'])
        self.create_companies(options['companies'])
        self.create_shops(options['shops'])
        self.create_contracts()
        self.create_employees()
        self.create_wallets()
        self.create_orders(options['orders'])

        self.stdout.write(self.style.SUCCESS("Seeding completed successfully!"))

    # -------- Helpers --------

    def generate_phone(self):
        return "09" + "".join([str(random.randint(0, 9)) for _ in range(9)])

    def generate_national_id(self):
        while True:
            code = "".join([str(random.randint(0, 9)) for _ in range(11)])
            if not Company.objects.filter(national_id=code).exists():
                return code

    # -------- Clear --------

    def clear_db(self):
        if not settings.DEBUG:
            self.stdout.write(
                self.style.ERROR("This command is disabled in PRODUCTION environment!")
            )
            return

        self.stdout.write("Clearing database (preserving admin users)...")

        # Use default database explicitly
        db = 'default'

        # Delete transactional data first
        Transaction.objects.using(db).all().delete()
        OrderItem.objects.using(db).all().delete()
        Order.objects.using(db).all().delete()

        # Delete financial and relational data
        Wallet.objects.using(db).all().delete()
        Employee.objects.using(db).all().delete()

        CompanyShopContract.objects.using(db).all().delete()

        # Delete shop related data
        Product.objects.using(db).all().delete()
        Shop.objects.using(db).all().delete()

        # Delete companies
        Company.objects.using(db).all().delete()

        # Finally delete all users except admin users
        User.objects.using(db).exclude(
            is_superuser=True,
            is_staff=True,
            is_active=True
        ).delete()

        self.stdout.write(
            self.style.SUCCESS("Database successfully cleared (admins preserved)!")
        )

    # -------- Reset --------

    def reset_database(self):
        self.stdout.write("Resetting database...")

        Transaction.objects.all().delete()
        OrderItem.objects.all().delete()
        Order.objects.all().delete()
        Wallet.objects.all().delete()
        Employee.objects.all().delete()
        CompanyShopContract.objects.all().delete()
        Product.objects.all().delete()
        Shop.objects.all().delete()
        Company.objects.all().delete()

        # حذف کاربران غیر ادمین
        User.objects.filter(
            is_superuser=False
        ).delete()

        self.stdout.write(self.style.WARNING("Database reset completed (superusers preserved)!"))


    # -------- Users --------

    def create_users(self, count):
        self.stdout.write(f"Creating {count} users...")

        for i in range(count):
            role = random.choice(['employee', 'company_manager'])

            User.objects.create_user(
                username=f"user{i}",
                email=fake.email(),
                phone=self.generate_phone(),
                role=role,
                password="123456"
            )

    # -------- Companies --------

    def create_companies(self, count):
        self.stdout.write(f"Creating {count} companies...")

        for _ in range(count):
            Company.objects.create(
                name=fake.company(),
                address=fake.address(),
                phone=self.generate_phone(),
                national_id=self.generate_national_id(),
            )

    # -------- Shops & Products --------

    def create_shops(self, count):
        self.stdout.write(f"Creating {count} shops...")

        for _ in range(count):
            shop = Shop.objects.create(
                name=fake.company(),
                address=fake.address(),
                phone=self.generate_phone(),
                is_active=True
            )

            for _ in range(10):
                Product.objects.create(
                    shop=shop,
                    name=fake.word(),
                    price=random.randint(10000, 500000),
                    stock=random.randint(10, 100),
                    is_available=True
                )

    # -------- Contracts --------

    def create_contracts(self):
        self.stdout.write("Creating company-shop contracts...")

        companies = Company.objects.all()
        shops = Shop.objects.all()

        for company in companies:
            selected = random.sample(list(shops), min(3, shops.count()))

            for shop in selected:
                CompanyShopContract.objects.get_or_create(
                    company=company,
                    shop=shop,
                    is_active=True
                )

    # -------- Employees --------

    def create_employees(self):
        self.stdout.write("Creating employees...")

        users = User.objects.filter(role='employee')
        companies = Company.objects.all()

        for user in users:
            Employee.objects.create(
                user=user,
                company=random.choice(companies),
                credit_limit=random.randint(1_000_000, 10_000_000),
                is_active=True
            )

    # -------- Wallets --------

    def create_wallets(self):
        self.stdout.write("Creating wallets...")

        employees = Employee.objects.all()

        for emp in employees:
            Wallet.objects.create(
                employee=emp,
                balance=random.randint(500_000, 5_000_000)
            )

    # -------- Orders --------

    def create_orders(self, count):
        self.stdout.write(f"Creating {count} orders...")

        employees = Employee.objects.all()

        for _ in range(count):
            employee = random.choice(employees)

            shops = Shop.objects.filter(
                contracts__company=employee.company,
                is_active=True
            )

            if not shops.exists():
                continue

            shop = random.choice(shops)

            order = Order.objects.create(
                employee=employee,
                shop=shop,
                total_price=0,
                status=random.choice(['pending', 'completed'])
            )

            products = Product.objects.filter(shop=shop, is_available=True)

            total = 0

            selected_products = random.sample(
                list(products),
                min(3, products.count())
            )

            for product in selected_products:
                qty = random.randint(1, 3)

                OrderItem.objects.create(
                    order=order,
                    product=product,
                    quantity=qty,
                    price=product.price
                )

                total += product.price * qty

            order.total_price = total
            order.save()

            Transaction.objects.create(
                wallet=employee.wallet,
                amount=total,
                type="withdraw",
                description="Order payment"
            )
