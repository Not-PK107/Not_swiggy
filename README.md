<<<<<<< HEAD
# QuickBite 🍔 - Modern Food Delivery App
=======
# Not_swiggy# QuickBite 🍔 - Modern Food Delivery App
>>>>>>> f15af4cba13c221194b62e44df135756ebfbad54

A full-stack, production-quality food delivery web application built with FastAPI, React, TypeScript, and Tailwind CSS.

---

## Table of Contents
1. [Features](#features)
2. [Tech Stack](#tech-stack)
3. [Prerequisites](#prerequisites)
4. [Installation & Setup](#installation--setup)
   - [Backend Setup](#backend-setup)
   - [Frontend Setup](#frontend-setup)
5. [Project Structure](#project-structure)
6. [API Documentation](#api-documentation)
7. [Usage](#usage)
8. [License](#license)

---

## Features
- 🔐 User authentication (sign up / log in) with JWT tokens
- 🏪 Browse restaurants by category, cuisine, or search
- 📋 View restaurant menus with veg/non-veg indicators
- 🛒 Add items to cart with quantity controls
- 📦 Checkout and place orders
- 📜 View order history
- 💾 Cart persistence via localStorage
- 📱 Responsive design for mobile and desktop
- ✨ Smooth animations with Framer Motion
- 🎨 Beautiful UI with Tailwind CSS

---

## Tech Stack

### Backend
- **FastAPI** - Modern, fast web framework for Python
- **SQLAlchemy 2.0** - SQL ORM
- **SQLite** - Database (easy for development; can be switched to PostgreSQL)
- **Pydantic** - Data validation
- **Python-JOSE** - JWT token handling
- **Passlib** - Password hashing with bcrypt
- **Alembic** - Database migrations (optional)

### Frontend
- **React 18** - UI library
- **TypeScript** - Type safety
- **Vite** - Fast build tool
- **Tailwind CSS** - Utility-first CSS framework
- **React Router 6** - Client-side routing
- **TanStack Query (React Query)** - Data fetching/caching
- **Axios** - HTTP client
- **Framer Motion** - Animations
- **Lucide React** - Beautiful icons
- **React Hook Form** - Form handling

---

## Prerequisites
Make sure you have these installed on your machine:
- **Python 3.10+** (https://www.python.org/downloads/)
- **Node.js 18+ & npm 9+** (https://nodejs.org/en/download/)

---

## Installation & Setup

### Clone the repository
```bash
git clone https://github.com/[your-username]/quickbite.git
cd quickbite
```

---

### Backend Setup

1. **Navigate to the backend directory**:
   ```bash
   cd backend
   ```

2. **Create a virtual environment**:
   - Windows (PowerShell):
     ```bash
     python -m venv venv
     .\venv\Scripts\Activate.ps1
     ```
   - macOS/Linux:
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize the database & seed sample data**:
   ```bash
   python init_db.py
   ```

5. **Start the backend server**:
   ```bash
   uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
   ```
   The backend will run at `http://127.0.0.1:8000`
   - API documentation (Swagger UI) is available at `http://127.0.0.1:8000/docs`
   - Health check endpoint: `http://127.0.0.1:8000/health`

---

### Frontend Setup

1. **Open a new terminal & navigate to the frontend directory**:
   ```bash
   cd frontend
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Start the frontend dev server**:
   ```bash
   npm run dev
   ```
   The frontend will open automatically in your browser at `http://localhost:5173`

---

## Project Structure

```
quickbite/
├── backend/
│   ├── app/
│   │   ├── api/                # API routes (auth, restaurants, menu, etc.)
│   │   ├── core/               # Config & security utilities
│   │   ├── database/           # DB session setup
│   │   ├── models/             # SQLAlchemy models
│   │   ├── repositories/       # Data access layer
│   │   ├── schemas/            # Pydantic schemas
│   │   ├── services/           # Business logic layer
│   │   ├── static/             # Static files
│   │   └── main.py             # FastAPI app entrypoint
│   ├── migrations/             # Alembic migrations
│   ├── scripts/                # Seed script
│   ├── init_db.py              # DB init & seed
│   ├── requirements.txt        # Python dependencies
│   └── .env.example            # Environment variables template
├── frontend/
│   ├── src/
│   │   ├── components/         # Reusable components
│   │   ├── context/            # React contexts (CartProvider)
│   │   ├── pages/              # Page components
│   │   ├── services/           # API client & services
│   │   ├── types/              # TypeScript type definitions
│   │   ├── App.tsx             # Main app component
│   │   ├── main.tsx            # Frontend entrypoint
│   │   └── index.css           # Global styles
│   ├── index.html
│   ├── package.json            # Node dependencies
│   ├── tsconfig.json           # TypeScript config
│   ├── vite.config.ts          # Vite config
│   ├── tailwind.config.js      # Tailwind config
│   └── postcss.config.js       # PostCSS config
└── README.md                   # This file!
```

---

## API Documentation
Once the backend server is running, visit:
- **Swagger UI**: `http://127.0.0.1:8000/docs` (interactive API docs)
- **ReDoc**: `http://127.0.0.1:8000/redoc` (cleaner API docs)

---

## Usage
1. Open `http://localhost:5173` in your browser
2. Sign up for a new account or log in with existing credentials
3. Browse restaurants, add items to your cart
4. Proceed to checkout and place your order!
5. View your order history in the "Orders" tab!

---

## License
This project is for educational purposes. Feel free to use it as a learning resource!
