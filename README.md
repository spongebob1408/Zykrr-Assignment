# AI Ticket Triage System

## Overview

This project implements an AI-inspired ticket triage system designed to automatically analyze incoming support tickets and determine their **category**, **priority level**, and a **confidence score**.

The objective of the system is to streamline customer support workflows by reducing manual effort in ticket sorting and prioritization.

The application is built using a lightweight full-stack architecture:

- **Backend:** Flask (Python)  
- **Frontend:** HTML, CSS, JavaScript  
- **Database:** SQLite  
- **Containerization:** Docker and Docker Compose  
- **Web Server / Reverse Proxy:** Nginx  

The system demonstrates how rule-based logic can provide an interpretable and efficient baseline solution for automated ticket classification.

---

# Key Features

- Automatic classification of support tickets into predefined categories  
- Priority assignment based on ticket content  
- Confidence score indicating classification certainty  
- Persistent ticket storage using SQLite  
- Simple web interface for submitting and reviewing tickets  
- Fully containerized architecture using Docker  
- Basic automated test cases for validation  

---

# Project Setup and Execution

## Prerequisites

Ensure the following tools are installed on your system:

- Docker  
- Docker Compose  

---

## Running the Application

Start the application using Docker Compose:

```bash
docker-compose down
docker-compose up --build
```

This command builds the containers and starts both the backend and frontend services.

---

## Accessing the Application

Once the containers are running, the services can be accessed at:

**Frontend Interface**

```
http://localhost:8080
```

**Backend API**

```
http://localhost:5000
```

---

## Running Test Cases

Ensure the backend service is running, then execute:

```bash
python test_app.py
```

This script validates the classification and priority logic using predefined test inputs.

---

# System Architecture

## High-Level Architecture

```
Frontend (Nginx)
      ↓
API Gateway (/api)
      ↓
Flask Backend
      ↓
SQLite Database
```

The frontend communicates with the backend through REST APIs, while Nginx serves the static frontend and routes API requests to the Flask service.

---

# System Components

## Frontend

The frontend provides a simple interface for users to submit support tickets and view classification results.

Responsibilities include:

- Accepting ticket descriptions  
- Sending requests to the backend via the Fetch API  
- Displaying classification output including category, priority, and confidence score  

---

## Backend (Flask)

The backend handles ticket processing and business logic.

### Main API Endpoints

**/tickets/analyze**

Processes and classifies incoming tickets.

**/tickets**

Retrieves stored tickets from the database.

The backend implements the rule-based classification logic and stores results in SQLite.

---

## Database

SQLite is used as the persistence layer due to its lightweight nature and simplicity.

Stored information includes:

- Ticket description  
- Assigned category  
- Priority level  
- Confidence score  

---

## Containerization (Docker)

The application is containerized to ensure consistent environments across development and deployment.

Key aspects:

- Backend and frontend run in separate containers  
- Nginx acts as a reverse proxy  
- Docker Compose orchestrates the entire application stack  

---

# Ticket Classification Logic

The system uses a keyword-based rule engine to classify tickets into one of the following categories:

- Billing  
- Technical  
- Account  

### Example Keyword Mapping

```python
Billing: ["refund", "payment", "invoice"]
Technical: ["error", "bug", "issue"]
Account: ["login", "password", "account"]
```

When keywords from a category are detected in a ticket, the system assigns the corresponding classification.

---

# Priority Assignment

Ticket priority is determined using simple rule-based conditions.

| Condition | Assigned Priority |
|----------|-------------------|
| Contains "urgent" or "asap" | P1 |
| Billing related issues | P2 |
| All other tickets | P3 |

This approach ensures that urgent or financially sensitive issues receive higher priority.

---

# Confidence Score

The confidence score reflects the strength of the classification decision.

It is calculated using the formula:

```
confidence = matched_keywords / total_keywords_in_category
```

### Example

- 1 keyword match out of 3 → **0.33**  
- Strong rule-based classification → **0.95**

This metric helps estimate the reliability of the system's decision.

---

# Custom Rule Example

## Refund Rule

If a ticket contains the keyword **"refund"**, the system applies a predefined rule:

- Category → **Billing**  
- Priority → **P1**  
- Confidence → **0.95**

### Rationale

Refund requests directly impact customer satisfaction and revenue. Therefore, they are treated as high-priority cases to ensure faster resolution.

---

# Example Test Cases

## Test Case 1

**Input**

```
I need refund asap
```

**Output**

```
Category: Billing
Priority: P1
Confidence: 0.95
```

---

## Test Case 2

**Input**

```
There is a bug in the system
```

**Output**

```
Category: Technical
Priority: P3
Confidence: 0.33
```

---

## Test Case 3

**Input**

```
I forgot my password
```

**Output**

```
Category: Account
Priority: P3
Confidence: 0.33
```

---

# Design Decisions

Several design choices were made to keep the system simple, transparent, and easy to extend:

- Rule-based classification ensures interpretability and fast processing  
- SQLite provides lightweight persistence without external database setup  
- Docker simplifies environment management and deployment  
- Nginx enables efficient static file serving and API routing  

---

# Trade-offs and Limitations

While the system provides a functional baseline, certain limitations exist:

- Rule-based classification lacks contextual language understanding  
- Keyword dependence may fail to capture edge cases or synonyms  
- Scalability is limited compared to ML-based solutions  

These trade-offs were accepted to maintain simplicity and transparency in the system design.

---

# Future Improvements

Potential enhancements include:

- Implementing **TF-IDF with machine learning classifiers**  
- Integrating **LLM-based ticket classification**  
- Enhancing the user interface with ticket history and analytics  
- Adding authentication and role-based access control  
- Deploying the system to a cloud environment such as **AWS** or **GCP**  

---

# Reflection

This project demonstrates how a simple rule-based approach can effectively address real-world problems in support ticket management.

Through this implementation, the following concepts were explored:

- Designing RESTful APIs  
- Building a full-stack web application  
- Containerizing services using Docker  
- Implementing interpretable classification logic  

The system serves as a practical foundation that can evolve into a more advanced AI-driven ticket triage solution.

---

# Conclusion

The AI Ticket Triage System provides a structured approach to automatically classifying and prioritizing support tickets. While intentionally lightweight, the architecture is designed to be extensible, allowing future integration of machine learning or large language models to improve classification accuracy and scalability.
