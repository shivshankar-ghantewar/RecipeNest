# 🍽️ RecipeNest - Recipe Sharing & Discovery Platform

RecipeNest is a Django-based recipe sharing and discovery web application where users can explore recipes, share their own recipes, and discover new cooking ideas. It also includes an AI-powered cooking assistant to help users with recipes, ingredients, cooking instructions, and food-related questions.

## 🚀 Features

### 👤 User Features
- User Registration and Login
- User Profile
- Explore Available Recipes
- View Detailed Recipe Information
- Add Your Own Recipes
- Upload Recipe Images
- Manage User Recipes
- Browse Recipes

### 🍲 Recipe Features
- Recipe Name and Description
- Ingredients Information
- Recipe Image Upload
- Recipe Details Page
- Print Recipe
- Social Media Sharing
- WhatsApp, Facebook and Telegram Sharing
- Copy Recipe Link

### 🤖 AI Cooking Assistant
- AI-powered floating chatbot
- Get recipe suggestions
- Discover recipes using available ingredients
- Get step-by-step cooking instructions
- Ingredient substitution suggestions
- Cooking tips and guidance
- Powered by FreeModel API using an OpenAI-compatible interface

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend Programming |
| Django | Web Framework |
| SQLite | Database |
| HTML5 | Web Structure |
| CSS3 | Styling |
| Bootstrap 5 | Responsive UI |
| JavaScript | Frontend Interactions |
| OpenAI Python SDK | AI API Integration |
| FreeModel API | AI Model Provider |

## 📂 Project Structure

```text
RecipeNest/
│
├── manage.py
├── db.sqlite3
│
├── RecipeNest/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── myapp/
│   ├── migrations/
│   ├── templates/
│   │   ├── home.html
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── explore_recipes.html
│   │   ├── recipe.html
│   │   ├── add_recipe.html
│   │   ├── ai_assistant.html
│   │   └── ai_floating.html
│   │
│   ├── static/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── media/
│   └── recipes/
│
├── .env
├── .gitignore
└── requirements.txt
```

*Note: Update the structure according to your actual project files.*

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/shivshankar-ghantewar/RecipeNest
```

### 2. Open Project Directory

```bash
cd RecipeNest
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install django pillow openai python-dotenv
```

### 5. Configure Environment Variables

Create a `.env` file in the same directory as `manage.py`.

```env
FREEMODEL_IN_API_KEY=your_actual_api_key
FREEMODEL_MODEL=glm-5.3-flash
```

Get your API key from [FreeModel](https://freemodel.in/).

**Important:** Never upload your actual API key to GitHub.

### 6. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Run Development Server

```bash
python manage.py runserver
```

Open your browser:

```text
http://127.0.0.1:8000/
```

## 🤖 AI Integration

RecipeNest includes an AI cooking assistant integrated using the FreeModel API.

The application uses the OpenAI Python SDK with a custom API endpoint.

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://freemodel.in/v1",
    api_key=settings.FREEMODEL_IN_API_KEY,
    timeout=60.0,
    max_retries=3
)
```

The AI assistant helps users discover recipes, understand cooking methods, and get ingredient suggestions.

## 🗄️ Database

RecipeNest uses SQLite for storing application data.

Main database models include:

- **Users:** Stores user information.
- **Owner:** Stores owner login information.
- **Recipe:** Stores recipe details and connects recipes to users using a ForeignKey relationship.

## 🔒 Security Notes

- Keep API keys inside environment variables.
- Never commit `.env` to GitHub.
- Use Django CSRF protection for forms and AJAX requests.
- For production, use secure password hashing and Django authentication.
- Configure `DEBUG=False` and production settings before deployment.

## 🔮 Future Enhancements

- Recipe Categories and Filters
- Favorite Recipes
- Recipe Ratings and Reviews
- Search Recipes by Ingredients
- Personalized Recipe Recommendations
- Improved User Dashboard
- Nutrition Information
- Recipe Management for Admin
- Production Deployment

## 👨‍💻 Developer

**Shivshankar Ghantewar**

- GitHub: https://github.com/shivshankar-ghantewar
- LinkedIn: https://linkedin.com/in/shivshankar-ghantewar/

---

⭐ If you like this project, consider giving it a star on GitHub!

**RecipeNest - Discover, Cook & Share!** 🍽️
