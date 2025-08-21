
# 🍽️ MealMate – Restaurant Menu & Customer Portal

**MealMate** is a Django web application that allows restaurant owners to manage their menu and customers to sign up, browse food items, and place orders — all through beautifully styled and responsive interfaces.

---

## 📁 Folder Structure

```
Mealmate/
│
├── db.sqlite3
├── manage.py
├── Mealmate/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── delivery/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   ├── views.py
│   ├── migrations/
│   └── templates/delivery/
│       ├── add_restaurant.html
│       ├── admin_home.html
│       ├── cart.html
│       ├── checkout.html
│       ├── customer_home.html
│       ├── customer_menu.html
│       ├── fail.html
│       ├── index.html
│       ├── orders.html
│       ├── show_restaurant.html
│       ├── signin.html
│       ├── signup.html
│       ├── success.html
│       ├── update_menu.html
│       └── update_restaurant.html
```

---

## ✨ Features

- 👤 User Sign Up & Sign In
- 📃 Restaurant Owner Home Dashboard
- 🍽️ Show Restaurant Menus with images, description, and price
- ➕ Add / Update Menu Items
- 🛒 Customer Cart and Checkout Flow
- ✅ Beautiful Success / Fail confirmation pages

---

## ⚙️ How to Run

1. **Create Virtual Environment**

```bash
python -m venv myenv
myenv\Scripts\activate  # Windows
# OR
source myenv/bin/activate  # macOS/Linux
```

2. **Install Django**

```bash
pip install django
```

3. **Run Migrations**

```bash
python manage.py makemigrations
python manage.py migrate
```

4. **Start the Development Server**

```bash
python manage.py runserver
```

Then visit: `http://127.0.0.1:8000/`

---

## 🖼️ UI Overview

- Pages are designed with embedded CSS using modern colors, gradients, hover effects, and clean Google Fonts.
- Fully responsive layout for forms and tables.
- Consistent styling across signup, menu, cart, and admin sections.

---

## 🔧 Tech Stack

- **Backend**: Django (Python)
- **Frontend**: HTML5, CSS3 (custom inline and embedded)
- **Database**: SQLite (default)

---

## 📜 License

This project is licensed under the [MIT License](https://opensource.org/licenses/MIT)
