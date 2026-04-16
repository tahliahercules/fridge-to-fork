# 🥕 FridgeToFork — Ingredient‑Based Recipe Generator

FridgeToFork is a full‑stack recipe recommendation application that helps users turn leftover ingredients into real meals.  
It combines a local MySQL database with external API data to generate accurate, flexible recipe suggestions.

This project was developed as part of a final group assignment during the CodeFirstGirls Software Engineering Degree .  
This repository contains **my personal, cleaned, and organised version** of the project.

---

## ✨ Features

- Ingredient‑based recipe matching  
- Integration with TheMealDB API  
- Local MySQL database for structured recipe storage  
- Flask backend with modular service layers  
- Clean separation of concerns (models, services, routes)  
- Input validation and error handling  
- Responsive HTML templates (Jinja2)  
- Static assets for styling and UX  

---

## 🧠 My Contributions

### 🔹 Frontend
- Designed and built the full frontend using HTML, CSS, and Jinja2 templates  
- Created all page layouts, structure, and user flows  
- Implemented responsive design and styling for a clean user experience  
- Integrated dynamic data into templates using Jinja2  
- Built the UI for ingredient input, recipe results, and error states  
- Ensured accessibility, readability, and consistent visual design  

### 🔹 Backend
- Database schema design and SQL implementation  
- Python backend logic (matching engine, parsing, API client)  
- Error handling and input validation improvements  
- Code refactoring for readability and maintainability  
- Folder restructuring and project clean‑up  
- Documentation and README creation  

---

## 🛠 Tech Stack

- **Python** (Flask)  
- **MySQL**  
- **HTML / CSS / Jinja2**  
- **Requests** (API integration)  
- **Git / GitHub**  

---

## 🚀 How to Run the Project

To run the project locally, first install the required dependencies by running `pip install -r requirements.txt` in your terminal. Once the dependencies are installed, set up the MySQL database. Open MySQL Workbench, create a new database called `Recipe_generator` using `CREATE DATABASE Recipe_generator;`, then import the schema by going to File → Open SQL Script, selecting `schemas.sql`, and clicking the lightning bolt to execute it. After the database is created and the tables are imported, update your MySQL credentials inside `db.py` so the application can connect to your local database. Replace the placeholder password with your actual MySQL password inside the connection function:

```python
return mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_mysql_password",
    database="Recipe_generator"
)
```

With the database ready and credentials updated, start the Flask application by running python app.py in your terminal. Once the server starts, open your browser and go to http://127.0.0.1:5000 to use the application. You can now enter ingredients and generate recipe suggestions.

---

📂 Project Structure

fridge-to-fork/
│── app.py
│── config.py
│── db.py
│── main.py
│── models.py
│── requirements.txt
│── schemas.sql
│── services/
│── templates/
│── static/
│── tests/
│── database/


📌 Future Improvements

- Add user accounts and saved recipes
- Improve UI styling and responsiveness
- Add nutritional data
- Expand API integrations
- Add unit tests for service layers


👥 Group Project Disclaimer
This project was originally developed as part of a group assignment. This repository represents my personal version, including my own contributions, restructuring, and documentation.

👤 Author
Tahlia Hercules | Sheffield, UK