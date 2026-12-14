# QuickBite — Mini Restaurant Management

A small project using Django for backend APIs and Streamlit for the Python frontend.

## Features
- View food menu
- Add/edit menu items using Django admin
- Place an order with customer name and table number
- Automatically calculate the order total

Order tracking/status management is not included.

## Run on Windows

### 1. Open this folder in VS Code and create a virtual environment
```powershell
py -m venv venv
venv\Scripts\Activate.ps1
```

### 2. Install dependencies
```powershell
pip install -r requirements.txt
```

### 3. Set up and start Django
```powershell
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Keep this terminal running.

### 4. Add menu items
Open http://127.0.0.1:8000/admin/ and sign in.
Add MenuItem records, for example:
- Paneer Tikka — Starters — 220
- Veg Biryani — Main Course — 260
- Masala Dosa — South Indian — 140
- Cold Coffee — Beverages — 120

### 5. Start Streamlit in a second terminal
Activate the same virtual environment, then run:
```powershell
streamlit run frontend.py
```
Open the local URL shown in the terminal, usually http://localhost:8501.

## Project structure
```text
restaurant_management_small/
├── config/
├── restaurant/
├── frontend.py
├── manage.py
├── requirements.txt
└── README.md
```
