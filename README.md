# Course Recommendation System - Dockerized

A Machine Learning based Course Recommendation System containerized using Docker.

This application recommends similar Coursera courses based on a pre-trained recommendation model built using course similarity analysis.

## Features

* Course recommendation engine
* Interactive Streamlit web interface
* Dockerized deployment
* Lightweight and portable setup
* Beginner-friendly architecture

## Tech Stack

* Python
* Pandas
* NumPy
* Scikit-Learn
* Streamlit
* Docker

## Project Structure

```
.
├── main.py
├── courses.pkl
├── similarity.pkl
├── requirements.txt
├── Dockerfile
└── README.md
```

## Build Docker Image

```bash
docker build -t course-recommender .
```

## Run Container

```bash
docker run -p 8501:8501 course-recommender
```

Application:

http://localhost:8501

## Author

Shamel

## Disclaimer

This project is based on an open-source course recommendation system and has been modified, containerized, and maintained for DevOps learning and deployment practice.

