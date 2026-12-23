# 🔗 DSA Link Prediction Project

## 📌 About the Project

This project implements graph-based link prediction techniques to identify potential connections between nodes in a network.

It uses two algorithms:

- **Jaccard Similarity**
- **Katz Index**

The project processes a graph dataset, calculates link prediction scores, and generates the top K potential links.

## 🧠 Algorithms Implemented

### 1. Jaccard Similarity

Measures the similarity between two nodes based on their common neighbours.

### 2. Katz Index

Measures the connectivity between nodes by considering paths of different lengths in a graph.

## 📊 Project Execution Details

The program was successfully tested with:

- Total students (nodes): 327
- Total candidate pairs: 47,483
- Number of predictions generated: 20
- Algorithms: Jaccard Similarity and Katz Index

## 🛠️ Technologies Used

- Python
- Data Structures and Algorithms
- Graph Theory

## 📂 Project Structure

```text
DSA-Link-Prediction-Project/
│
├── link_prediction.py
├── test_caseA.py
├── test_caseB.py
├── test_caseC.py
├── contact-high-school-proj-graph.txt
├── design_description.txt
├── Jaccard.txt
├── Katz.txt
├── README.md
└── lab_exam3_project.zip
```

## ▶️ How to Run

### Prerequisites

- Python 3 installed.
- Git installed (for cloning the repository).

### Steps

**1. Clone the repository**

```bash
git clone https://github.com/Tisyha/DSA-Link-Prediction-Project.git
```

**2. Open the project folder**

```bash
cd DSA-Link-Prediction-Project
```

**3. Run the main program**

```bash
python link_prediction.py
```

**4. Enter the value of K**

Enter a positive integer, such as `20`, when prompted.

**5. View the generated results**

- `Jaccard.txt`
- `Katz.txt`

These files contain the top K predicted links and their corresponding scores.

## 🧪 Testing

The project includes three Python test files:

```bash
python test_caseA.py
python test_caseB.py
python test_caseC.py
```

## 👩‍💻 Author

**Tisyha**

B.Tech Computer Science Engineering Student

## 🎯 Learning Outcomes

- Understanding graph representation.
- Implementing graph-based algorithms.
- Exploring link prediction techniques.
- Practising Python programming and testing.

## 🌱 Future Improvements

- Add graph visualisations.
- Improve algorithm efficiency.
- Explore larger graph datasets.
- Develop an interactive interface for link prediction.
