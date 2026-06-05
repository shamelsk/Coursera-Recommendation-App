# 🎓 Course Recommendation System - Dockerized

A Machine Learning-based Course Recommendation System containerized using Docker.

This application recommends similar Coursera courses based on a pre-trained recommendation model that analyzes course similarity. The project has been containerized to provide a portable, reproducible, and platform-independent deployment environment.

---

## 🚀 Features

* Course recommendation engine powered by Machine Learning
* Interactive web interface built with Streamlit
* Containerized deployment using Docker
* Lightweight and easy-to-run setup
* Cross-platform compatibility
* Beginner-friendly project structure

---

## 🛠️ Tech Stack

| Technology   | Purpose              |
| ------------ | -------------------- |
| Python       | Backend Logic        |
| Pandas       | Data Processing      |
| NumPy        | Numerical Operations |
| Scikit-Learn | Recommendation Model |
| Streamlit    | Web Interface        |
| Docker       | Containerization     |

---

## 📂 Project Structure

```text
Course-Recommendation-System/
│
├── main.py
├── courses.pkl
├── similarity.pkl
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

---

## ⚙️ Prerequisites

Before running the application, ensure the following are installed:

* Python 3.9+
* Docker Engine
* Git

Verify Docker installation:

```bash
docker --version
```

---

# 🖥️ Running Locally (Without Docker)

### 1. Clone Repository

```bash
git clone https://github.com/shamelsk/Coursera-Recommendation-App.git
cd Coursera-Recommendation-App
```

### 2. Create Virtual Environment

Linux/macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

Windows:

```powershell
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Application

```bash
streamlit run main.py
```

### 5. Access Application

Open:

```text
http://localhost:8501
```

---

# 🐳 Running With Docker

### 1. Clone Repository

```bash
git clone https://github.com/shamelsk/Coursera-Recommendation-App.git
cd Coursera-Recommendation-App
```

### 2. Build Docker Image

```bash
docker build -t course-recommender .
```

### 3. Run Container

```bash
docker run -d -p 8501:8501 --name course-recommender course-recommender
```

### 4. Verify Container

```bash
docker ps
```

### 5. Access Application

Open:

```text
http://localhost:8501
```

---

## 🔍 Docker Commands

Stop Container:

```bash
docker stop course-recommender
```

Start Container:

```bash
docker start course-recommender
```

Remove Container:

```bash
docker rm -f course-recommender
```

Remove Image:

```bash
docker rmi course-recommender
```

---

## 📸 Application Preview

Add screenshots of the application here.

Example:

```text
screenshots/homepage.png
```

---

## 📈 Future Improvements

* Advanced recommendation algorithms
* Search functionality
* User authentication
* Cloud deployment (AWS ECS / Kubernetes)
* CI/CD pipeline using GitHub Actions

---

## 👨‍💻 Author

**Shamel Khan**

DevOps | Cloud | Docker | Linux

GitHub: https://github.com/shamelsk

---

