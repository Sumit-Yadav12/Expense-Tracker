# Expense Tracker

A web-based expense tracking application built with **Python** and **Django**. The project provides pages to add, view, edit, and delete expense transactions, along with a dashboard.

## Features

- Add a transaction
- View the transaction list
- Edit an existing transaction
- Delete a transaction
- View the expense dashboard

## Tech Stack

- **Backend:** Python, Django
- **Frontend:** HTML (Django templates)
- **Database:** SQLite
- **Version Control:** Git and GitHub

## Project Structure

```text
expense_tracker/
├── config/
├── expenses/
│   ├── migrations/
│   └── templates/
│       └── expenses/
│           ├── add_transaction.html
│           ├── dashboard.html
│           ├── delete_transaction.html
│           ├── edit_transaction.html
│           └── transaction_list.html
├── manage.py
├── requirements.txt
└── .gitignore
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Sumit-Yadav12/Expense-Tracker.git
cd Expense-Tracker
```

### 2. Create and activate a virtual environment

**Windows PowerShell:**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure the Django secret key

The `.env` file is intentionally not included in this repository. Create a file named `.env` in the project root and add your own Django secret key:

```env
DJANGO_SECRET_KEY=your_own_secret_key_here
```

Do not share or commit your `.env` file or secret key.

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Run the development server

```bash
python manage.py runserver
```

Open **http://127.0.0.1:8000/** in your browser.

## Author

**Sumit Yadav**


## Screenshots

### Expense Tracker Dashboard

![Expense Tracker Dashboard](screenshots/dashboard.png)


- GitHub: [Sumit-Yadav12](https://github.com/Sumit-Yadav12)
- LinkedIn: [Sumit Yadav](https://www.linkedin.com/in/sumit-yadav-b3ab13290)

---

This project was created for learning and practicing Django web development.
