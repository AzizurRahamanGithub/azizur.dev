# Django REST API for Portfolio

This is a Django REST Framework API for managing Education and Achievements data for the portfolio.

## Setup Instructions

### 1. Create Virtual Environment
\`\`\`bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
\`\`\`

### 2. Install Dependencies
\`\`\`bash
pip install -r requirements.txt
\`\`\`

### 3. Run Migrations
\`\`\`bash
python manage.py makemigrations
python manage.py migrate
\`\`\`

### 4. Create Superuser
\`\`\`bash
python manage.py createsuperuser
\`\`\`

### 5. Run Development Server
\`\`\`bash
python manage.py runserver
\`\`\`

The API will be available at `http://localhost:8000/api/`

## API Endpoints

- **Education:**
  - GET `/api/education/` - List all education
  - POST `/api/education/` - Create new education
  - GET `/api/education/{id}/` - Retrieve specific education
  - PUT `/api/education/{id}/` - Update education
  - DELETE `/api/education/{id}/` - Delete education

- **Achievements:**
  - GET `/api/achievements/` - List all achievements
  - POST `/api/achievements/` - Create new achievement
  - GET `/api/achievements/{id}/` - Retrieve specific achievement
  - PUT `/api/achievements/{id}/` - Update achievement
  - DELETE `/api/achievements/{id}/` - Delete achievement

## Admin Panel

Access the Django admin panel at `http://localhost:8000/admin/` to manage Education and Achievements.
