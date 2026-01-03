# MarketPro - Online Shopping Platform

MarketPro is a modern e-commerce platform built with Django, offering a seamless shopping experience with a beautiful user interface.

## Features

- 🛍️ **Product Catalog** - Browse and search products by category
- 🛒 **Shopping Cart** - Add, remove, and manage items in your cart
- 📦 **Order Management** - Place orders with delivery information
- 💳 **Multiple Payment Methods** - Support for Payme, Click, Cards, and Cash
- 🔐 **User Authentication** - Secure login and registration system
- 📱 **Responsive Design** - Beautiful UI with Tailwind CSS
- 🔍 **Product Search** - Quick search functionality
- ⭐ **Product Reviews** - Rate and review products
- 📞 **Contact & Support** - FAQ and contact pages

## Tech Stack

- **Backend**: Django 5.1.4
- **Database**: MySQL
- **Frontend**: HTML, Tailwind CSS, Font Awesome
- **Language**: Python 3.x

## Installation

### Prerequisites

- Python 3.8+
- MySQL Server
- pip (Python package manager)

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/MarketPro.git
   cd MarketPro
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv

   # On Windows
   venv\Scripts\activate

   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   - Copy `.env.example` to `.env`
   ```bash
   cp .env.example .env
   ```
   - Edit `.env` file with your database credentials:
   ```env
   SECRET_KEY=your-secret-key-here
   DEBUG=True
   DB_NAME=your_database_name
   DB_USER=your_database_user
   DB_PASSWORD=your_database_password
   DB_HOST=127.0.0.1
   DB_PORT=3306
   ```

5. **Create MySQL database**
   ```sql
   CREATE DATABASE WebShop CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   ```

6. **Run migrations**
   ```bash
   python manage.py migrate
   ```

7. **Create superuser (admin)**
   ```bash
   python manage.py createsuperuser
   ```

8. **Collect static files**
   ```bash
   python manage.py collectstatic
   ```

9. **Run development server**
   ```bash
   python manage.py runserver
   ```

10. **Access the application**
    - Website: http://127.0.0.1:8000/
    - Admin Panel: http://127.0.0.1:8000/admin/

## Project Structure

```
MarketPro/
├── core/                   # Project settings
│   ├── settings.py        # Django settings
│   ├── urls.py            # Main URL configuration
│   └── wsgi.py
├── MarketPro/             # Main application
│   ├── models.py          # Database models
│   ├── views.py           # View functions
│   ├── forms.py           # Django forms
│   ├── urls.py            # App URLs
│   ├── admin.py           # Admin configuration
│   └── templates/         # HTML templates
│       └── MarketPro/
│           ├── home.html
│           ├── cart.html
│           ├── checkout.html
│           ├── contact.html
│           ├── faq.html
│           └── ...
├── static/                # Static files (CSS, JS, images)
├── media/                 # User uploaded files
├── requirements.txt       # Python dependencies
├── manage.py             # Django management script
└── .env                  # Environment variables (not in git)
```

## Database Models

- **Foydalanuvchi** - User accounts
- **Category** - Product categories
- **Mahsulot** - Products
- **Savat** - Shopping cart
- **Buyurtma** - Orders
- **OrderDetails** - Order line items
- **Tolov** - Payments
- **Sharh** - Product reviews

## Pages

- **Home** - Landing page with featured products
- **Catalog** - Full product listing with search and filters
- **Product Detail** - Individual product information
- **Cart** - Shopping cart management
- **Checkout** - Order placement form
- **About** - About MarketPro
- **Payment Methods** - Available payment options
- **Returns** - Return policy
- **FAQ** - Frequently asked questions
- **Contact** - Contact form and information

## Admin Panel

Access the admin panel at `/admin/` to manage:
- Products and categories
- Orders and payments
- Users
- Reviews

## Security Notes

- Never commit `.env` file to version control
- Change `SECRET_KEY` in production
- Set `DEBUG=False` in production
- Use strong database passwords
- Configure `ALLOWED_HOSTS` for your domain

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License.

## Contact

For questions or support:
- Email: info@marketpro.uz
- Telegram: @marketpro_uz
- Location: Buxoro shahri, M.Iqbol ko'chasi, 11-uy

## Screenshots

[Add screenshots of your application here]

---

Built with ❤️ using Django and Tailwind CSS
