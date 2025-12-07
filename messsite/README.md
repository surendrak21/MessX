# IITK Mess Extra Meal Booking Portal

A Django-based web application for IIT Kanpur students to **pre-book extra mess items** (e.g., chicken, paneer, veg roll) for **lunch and dinner**.  
The goal is to help the mess manager plan quantities better and reduce food wastage.

---

## Features

### Student Side

- 🔐 **Authentication**
  - User registration & login using Django’s auth system
  - Protected booking pages (only logged-in students can book)

- 🍽️ **Meal Booking**
  - Separate pages for:
    - `/booking/lunch/` – Lunch extra booking
    - `/booking/dinner/` – Dinner extra booking
  - Extra items for each meal (Lunch/Dinner) loaded dynamically from database
  - Student can:
    - Select date
    - Choose extra item
    - Enter quantity
    - Submit booking
  - Current day bookings are shown in a table on the same page

- 🏠 **Home Page**
  - Clean, portal-style UI in English
  - Short description of the system and its benefits
  - Quick CTA button: “Book Extra Meal”
  - Embedded PDF for the monthly/basic mess menu:
    - `mess/static/mess/messaugmenu.pdf` displayed on the home page

> **Note:** “My Bookings” page is planned but not fully implemented yet.

---

### Mess Manager (Admin) Side

- 🔑 Django Admin interface at `/admin/`
- Can manage:
  - **Extra Items** (Chicken, Paneer, Veg Roll, etc.)
  - **Bookings** (who booked what, when, and how much)
- Per-item configuration:
  - Name
  - Price
  - Meal type: `Lunch` or `Dinner`
  - Active / Inactive toggle (item availability)

A summary/dashboard view (e.g., total quantity per item per day) can be added later on top of this model.

---

## Tech Stack

- **Backend:** Django 6.x
- **Language:** Python 3.12
- **Database:** SQLite (default Django DB)
- **Frontend:** HTML + CSS (each page has its own CSS file)
- **Auth:** Django built-in authentication
- **Template Engine:** Django Templates

Project structure (simplified):

```text
mess_management/
└── messsite/
    ├── manage.py
    ├── mess/                 # Main app
    │   ├── models.py         # ExtraItem, Booking models
    │   ├── views.py          # Home, auth, booking views
    │   ├── urls.py           # App URLs
    │   ├── templates/
    │   │   └── mess/
    │   │       ├── base.html
    │   │       ├── home.html
    │   │       ├── login.html
    │   │       ├── register.html
    │   │       ├── lunch_booking.html
    │   │       └── dinner_booking.html
    │   └── static/
    │       └── mess/
    │           ├── base.css
    │           ├── home.css
    │           ├── login.css
    │           ├── register.css
    │           ├── lunch.css
    │           ├── dinner.css
    │           └── messaugmenu.pdf
    └── messsit/
        ├── settings.py
        ├── urls.py
        └── ...


Setup Instructions
1. Clone / Copy the Project

Place the code in a folder, for example:

C:\Users\YOUR_USER\Desktop\mess_management\messsite


Open a terminal / PowerShell in the messsite directory.

2. Create & Activate Virtual Environment

From mess_management (one level above messsite):

python -m venv myenv
myenv\Scripts\activate


You should see:

(myenv) C:\Users\...\mess_management>


Then go inside the project:

cd messsite

3. Install Dependencies
pip install django


(If you need more packages later, add them here.)

4. Apply Migrations
python manage.py migrate


This creates the SQLite database (db.sqlite3).

5. Create Superuser (Mess Manager)
python manage.py createsuperuser


Follow the prompts to set username, email, and password.
This user will log into /admin/.

6. Run Development Server
python manage.py runserver


Open the browser at:

Home: http://127.0.0.1:8000/

Admin: http://127.0.0.1:8000/admin/

Using the Application
1. Configure Extra Items (Admin)

Go to /admin/ and log in as superuser.

Open Extra items (ExtraItem model).

Add entries like:

Chicken Curry – price: 90, meal_type: Lunch, active: ✅

Tawa Paneer – price: 80, meal_type: Dinner, active: ✅

Veg Roll – price: 40, meal_type: Lunch, active: ✅

These items will appear in the booking dropdowns for the respective meals.

2. Student Registration and Login

Open http://127.0.0.1:8000/register/ to create a new account.
(User is automatically logged in after registration.)

Or log in via http://127.0.0.1:8000/login/.

3. Booking Extra Meals

Lunch Booking:
Go to http://127.0.0.1:8000/booking/lunch/

Dinner Booking:
Go to http://127.0.0.1:8000/booking/dinner/

On each page:

Select date

Choose extra item from dropdown (data from ExtraItem model)

Enter quantity

Click Book Lunch / Book Dinner

Your bookings for today will show in a table below the form.