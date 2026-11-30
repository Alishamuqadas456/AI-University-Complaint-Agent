# 🤖 Smart Campus Complaint Agent

## 📌 Project Overview

Smart Campus Complaint Agent is a **Python-based AI project** designed to automate university complaint management. It acts as an intelligent assistant that receives student complaints, classifies them into relevant university departments, prioritizes issues, and helps manage complaint handling efficiently.

The system uses Artificial Intelligence and Machine Learning techniques to make complaint processing faster, smarter, and more organized.

## 🎯 Objectives

- Automatically classify student complaints.
- Identify the appropriate university department.
- Prioritize complaints based on their urgency.
- Improve complaint management and handling.
- Reduce manual effort in university administration.

## 🛠️ Technologies Used

- **Python** – Main programming language.
- **TF-IDF** – Converts complaint text into numerical features.
- **Logistic Regression** – Machine Learning classification algorithm.
- **Rule-Based Classification** – Detects important security-related keywords.
- **A* Search Algorithm** – Helps schedule complaints based on priority and waiting time.

## 🏢 Complaint Categories

The system classifies complaints into five categories:

1. Academics
2. Facilities
3. IT
4. Security
5. Transport

## 📂 Project Structure

```text
Smart-Campus-Complaint-Agent/
│
├── main.py
├── agent.py
├── classifier.py
├── data.py
├── triage.py
├── search.py
├── complaint.py
│
└── README.md
```

## ⚙️ How It Works

1. A student submits a university-related complaint.
2. The system checks for important security-related keywords.
3. TF-IDF processes the complaint text.
4. Logistic Regression predicts the
