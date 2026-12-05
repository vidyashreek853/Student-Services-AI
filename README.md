# Student Services AI 🎓

An AI-powered Student Services platform designed to help students get information and assistance related to college admission, examinations, and placements.

## 🚀 Features

- **Admission Assistance:** Helps students with admission-related queries and information.
- **Exam Assistance:** Provides support for examination-related queries.
- **Placement Assistance:** Helps students with placement and career-related information.
- **AI-Powered Responses:** Uses AI and LangGraph to process and handle student queries.
- **API Integration:** Built using FastAPI to provide API endpoints.

## 🛠️ Technologies Used

- Python
- FastAPI
- LangGraph
- Groq
- LangChain
- Docker
- Pydantic

## 📁 Project Structure

```text
Student-Services-AI/
│
├── src/
│   └── (Application source code)
│
├── tests/
│   └── (Test files)
│
├── Dockerfile
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd Student-Services-AI
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file and add the required API keys.

**Note:** Never upload your `.env` file or API keys to GitHub.

### 5. Run the application

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

Adjust the application module path if your FastAPI file is located elsewhere.

## 🐳 Run with Docker

Build the Docker image:

```bash
docker build -t student-services-ai .
```

Run the container:

```bash
docker run -d --name student-ai -p 8000:8000 student-services-ai
```

## 🌐 API Documentation

After starting the application, open:

```text
http://localhost:8000/docs
```

## 🎯 Project Objective

The main objective of Student Services AI is to simplify student support by providing AI-based assistance for admission, examination, and placement-related queries through a single platform.

## 👩‍💻 Author

**Vidyashree Khot**

## 📌 Project Status

Developed as an AI-based student assistance project. Features and functionality may be updated in future versions.
