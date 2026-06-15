Markdown
# 🎬 Movies Management API

![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

A lightweight and robust backend REST API built with **FastAPI** to manage a movie database. This project supports full CRUD operations, advanced filtering, and collection management.

---

## 🚀 Features & Endpoints

### 📌 General
* `GET /` ➔ Check server connection status.

### 🍿 Movies Management
* `GET /movies` ➔ Retrieve the complete list of movies.
* `GET /movies/count` ➔ Get the total number of movies currently in the database.
* `GET /movies/{movie_id}` ➔ Retrieve details of a specific movie by its ID.
* `POST /movies` ➔ Add a new movie (Validates if the ID already exists).
* `PUT /movies/{movie_id}` ➔ Update an existing movie's data using a request body.
* `DELETE /movies/{movie_id}` ➔ Remove a specific movie by its ID.
* `DELETE /movies` ➔ Clear and delete all movies from the database.

### 🔍 Search & Filters
* `GET /movies/search/genre` ➔ Filter movies by a specific genre (Query parameter).
* `GET /movies/search/year` ➔ Filter movies by a specific release year (Query parameter).

---

## 🛠️ Tech Stack

* **Backend Framework:** FastAPI
* **ASGI Server:** Uvicorn
* **Language:** Python 3
* **Data Source:** In-memory storage (`data.py`)

---

## 💻 Installation & Local Setup

Follow these simple steps to run the project locally on your machine:

### 1️⃣ Clone the Repository
```bash
git clone [https://github.com/ezrakissous26-lang/Project-Movies-Menagement.git](https://github.com/ezrakissous26-lang/Project-Movies-Menagement.git)
cd Project-Movies-Menagement
2️⃣ Activate the Virtual Environment
Bash
# Windows (PyCharm Terminal or Command Prompt)
.\venv\Scripts\activate
3️⃣ Install Required Dependencies
Bash
pip install -r requirements.txt
4️⃣ Start the Uvicorn Server
Bash
uvicorn main:app --reload
The server will start running locally at: http://127.0.0.1:8000

📖 Interactive API Documentation
Once the server is running, you can explore and test every single route directly from your web browser using the interactive documentation:

🔐 Swagger UI: http://127.0.0.1:8000/docs