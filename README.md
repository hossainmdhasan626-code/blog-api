# blog-api

A RESTful Blog API built with Django and Django REST Framework. Users can register, log in with JWT authentication, write posts, and comment on them. Posts are organised into categories managed by admins, and deleted items are soft-deleted so no data is lost.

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

| Method | Endpoint                   | Description                       |
| :----- | :------------------------- | :-------------------------------- |
| `POST` | `/api/auth/register/`      | Register a new user account       |
| `POST` | `/api/auth/token/`         | Obtain JWT access & refresh token |
| `POST` | `/api/auth/token/refresh/` | Refresh JWT access token          |

### Categories

| Method   | Endpoint                     | Description                     |
| :------- | :--------------------------- | :------------------------------ |
| `GET`    | `/api/blog/categories/`      | List all categories             |
| `POST`   | `/api/blog/categories/`      | Create a new category           |
| `GET`    | `/api/blog/categories/<id>/` | Retrieve a specific category    |
| `PATCH`  | `/api/blog/categories/<id>/` | Update an existing category     |
| `DELETE` | `/api/blog/categories/<id>/` | Soft delete a specific category |

### Posts

| Method   | Endpoint                | Description                 |
| :------- | :---------------------- | :-------------------------- |
| `GET`    | `/api/blog/posts/`      | List all posts              |
| `POST`   | `/api/blog/posts/`      | Create a new post           |
| `GET`    | `/api/blog/posts/<id>/` | Retrieve a specific post    |
| `PATCH`  | `/api/blog/posts/<id>/` | Update an existing post     |
| `DELETE` | `/api/blog/posts/<id>/` | Soft delete a specific post |

### Comments

| Method   | Endpoint                                           | Description                          |
| :------- | :------------------------------------------------- | :----------------------------------- |
| `GET`    | `/api/blog/posts/<post_id>/comments/`              | List all comments of a specific post |
| `POST`   | `/api/blog/posts/<post_id>/comments/`              | Create a new comment on a post       |
| `PATCH`  | `/api/blog/posts/<post_id>/comments/<comment_id>/` | Update an existing comment           |
| `DELETE` | `/api/blog/posts/<post_id>/comments/<comment_id>/` | Soft delete a specific comment       |

---

## Authentication

Protected endpoints (`POST`, `PATCH`, `DELETE`, and certain `GET` routes, depending on your collection) require a JWT Access Token in the request header:

```http
Authorization: Bearer <your_access_token>
```
