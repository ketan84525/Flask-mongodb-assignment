# Flask & MongoDB Assignment

## Overview

This project demonstrates Flask API development and MongoDB Atlas integration. It includes a REST API endpoint that reads data from a backend JSON file and returns it as a JSON response. The project also contains a frontend form that submits user data to MongoDB Atlas, redirects to a success page upon successful insertion, and displays errors on the same page if submission fails.

---

## Features

### 1. Flask API Route
- Creates an `/api` endpoint.
- Reads data from a backend JSON file.
- Returns the data as a JSON response using Flask's `jsonify()` function.

### 2. MongoDB Atlas Form Submission
- Collects user data through an HTML form.
- Stores submitted data in MongoDB Atlas.
- Redirects to a success page after successful submission.
- Displays error messages on the same page if submission fails.

---

## Project Structure

```text
flask-mongodb-assignment/
│
├── app.py
├── data.json
├── requirements.txt
│
├── templates/
│   ├── index.html
│   └── success.html
│
└── README.md
```

---

## Technologies Used

- Python 3
- Flask
- MongoDB Atlas
- PyMongo
- HTML
- JSON

---

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/flask-mongodb-assignment.git
cd flask-mongodb-assignment
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Application

```bash
python app.py
```

Application will run at:

```text
http://127.0.0.1:5000
```

---

## API Endpoint

### GET /api

Returns data stored in `data.json`.

Example Response:

```json
[
  {
    "id": 1,
    "name": "Ketan"
  },
  {
    "id": 2,
    "name": "Rahul"
  }
]
```

---

## MongoDB Atlas Configuration

Replace the MongoDB connection string in `app.py`:

```python
MONGO_URI = "YOUR_MONGODB_ATLAS_CONNECTION_STRING"
```

Steps:

1. Create a MongoDB Atlas account.
2. Create a cluster.
3. Create a database user.
4. Configure network access.
5. Copy the connection string.
6. Paste it into `app.py`.

---

## Form Workflow

1. User opens the form page.
2. Enters Name and Email.
3. Clicks Submit.
4. Data is inserted into MongoDB Atlas.
5. User is redirected to the success page.
6. If an error occurs, the error message is displayed on the same page.

---

## Screenshots Included

- Flask server running in terminal
- `/api` endpoint JSON response
- Form page
- Successful submission page
- MongoDB Atlas collection with inserted data

---

## Author

**Ketan Vyas**