# blog-api

A brief description of what this API does.

## Tech Stack

- asgiref==3.14.0
- Django==5.2.20
- djangorestframework==3.18.3
- djangorestframework_simplejwt==5.5.1
- PyJWT==2.15.1
- sqlparse==0.6.1

## Setup & Installation

1. **Clone the repository:**

   ```bash
   git clone "https://github.com/hossainmdhasan626-code/blog-api.git"
   ```

2. **Create and activate a virtual environment:**

   ```bash
   python -m venv venv
   source venv/bin/activate # Linux or MacOs
   venv\Scripts\activate # For Windows
   ```

3. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations & start the server:**
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

## API Endpoints

### Accounts

| Method | Endpoint                            | Description                                      |
| :----- | :---------------------------------- | :----------------------------------------------- |
| `POST` | `/api/accounts/auth/register/`      | Register a new user account                      |
| `POST` | `/api/accounts/auth/token/`         | Obtain JWT access & refresh token _(verify URL)_ |
| `POST` | `/api/accounts/auth/token/refresh/` | Refresh JWT access token _(verify URL)_          |

### Categories

| Method   | Endpoint                   | Description                  |
| :------- | :------------------------- | :--------------------------- |
| `GET`    | `/api/blog/category/`      | List all categories          |
| `POST`   | `/api/blog/category/`      | Create a new category        |
| `GET`    | `/api/blog/category/<id>/` | Retrieve a specific category |
| `PATCH`  | `/api/blog/category/<id>/` | Update an existing category  |
| `DELETE` | `/api/blog/category/<id>/` | Delete a specific category   |

### Posts

| Method   | Endpoint                | Description              |
| :------- | :---------------------- | :----------------------- |
| `GET`    | `/api/blog/posts/`      | List all posts           |
| `POST`   | `/api/blog/posts/`      | Create a new post        |
| `GET`    | `/api/blog/posts/<id>/` | Retrieve a specific post |
| `PATCH`  | `/api/blog/posts/<id>/` | Update an existing post  |
| `DELETE` | `/api/blog/posts/<id>/` | Delete a specific post   |

### Comments

| Method   | Endpoint                                           | Description                          |
| :------- | :------------------------------------------------- | :----------------------------------- |
| `GET`    | `/api/blog/posts/<post_id>/comments/`              | List all comments of a specific post |
| `POST`   | `/api/blog/posts/<post_id>/comments/`              | Create a new comment on a post       |
| `PATCH`  | `/api/blog/posts/<post_id>/comments/<comment_id>/` | Update an existing comment           |
| `DELETE` | `/api/blog/posts/<post_id>/comments/<comment_id>/` | Delete a specific comment            |
