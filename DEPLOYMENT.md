# Deployment Guide

## Local Docker Deployment

### 1. Build Docker Image

docker build -t incident-triage-copilot .

### 2. Run Docker Container

docker run -d -p 8000:8000 --name incident-copilot-container incident-triage-copilot

### 3. Verify Application

Open:
http://127.0.0.1:8000

### 4. API Documentation

Open:
http://127.0.0.1:8000/docs

### 5. Health Check

Endpoint:
GET /health

Expected response:

{
  "status": "healthy",
  "workflow": "ready"
}

## AWS Deployment Preparation

The application is containerized and can be prepared
for deployment using:

- Amazon EC2
- Amazon ECR
- Docker

AWS deployment is not yet performed.