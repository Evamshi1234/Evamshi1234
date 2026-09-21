# Hi there, I'm Evamshi Kumar Goud 👋

📊 **Aspiring Data Analyst** | 💡 Turning Raw Data into Actionable Insights

---

### 👨‍💻 About Me

- 💼 **Career Goal:** Actively seeking entry-level / junior roles as a **Data Analyst**
- 🌱 **Currently Learning:** Advanced Data Analytics, SQL Querying, Python, and Dashboarding
- ⚡ **Key Skills:** Data Cleaning, Exploratory Data Analysis (EDA), Statistical Analysis & Visualization
- 💬 **Ask me about:** Excel, SQL, Data Visualization, and Data Wrangling
- 📫 **How to reach me:** [evamshikumargoud@gmail.com](mailto:evamshikumargoud@gmail.com) | 📞 +91 63055558332

---

### 🛠️ Tech Stack & Tools

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![Excel](https://img.shields.io/badge/Microsoft_Excel-217346?style=for-the-badge&logo=microsoft-excel&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)

---

### 📈 GitHub Stats

<p align="left">
  <img src="https://github-readme-stats.vercel.app/api?username=Evamshi1234&show_icons=true&theme=tokyonight" alt="GitHub Stats" width="48%" />
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=Evamshi1234&layout=compact&theme=tokyonight" alt="Top Languages" width="48%" />
</p>

---

### 📬 Connect with Me

- 📧 **Email:** [evamshikumargoud@gmail.com](mailto:evamshikumargoud@gmail.com)
- 📞 **Phone:** +91 63055558332
- 💼 **LinkedIn:** [Your LinkedIn Profile URL Here](https://linkedin.com/in/)

# AI-Powered Behavioral and Graph-Based Transaction Anomaly Detection 💳🕵️‍♂️

An end-to-end, real-time fraud detection pipeline designed to flag abnormal transaction behaviors and block malicious activity before critical operations occur. This system handles severe class imbalances and scales effectively using a microservices architecture.

## 🚀 Key Features & Performance
- **High-Accuracy Classification:** Reached **94% model accuracy** utilizing an ensemble of gradient-boosted trees and isolation frameworks.
- **Graph-Based Fraud Detection:** Implemented Graph Neural Networks (GNNs) to map complex relationship networks and catch advanced collusive fraud patterns.
- **Real-Time Processing:** Integrated a streaming alert pipeline capable of analyzing telemetry and flagging transactions instantly.
- **Interactive UI Monitoring:** Shipped a live, production-ready operational dashboard for analytical reporting and fraud investigation.

## 🛠️ Tech Stack & Architecture
- **Languages & Core:** Python (NumPy, Pandas, Scikit-learn)
- **Machine Learning & Graphs:** XGBoost, CatBoost, Random Forest, Isolation Forest, NetworkX, Graph Neural Networks (GNNs)
- **Data Engineering & Alerting:** Apache Kafka, Redis, Target Encoding, SMOTE (Synthetic Minority Over-sampling Technique)
- **MLOps & Deployment:** MLflow (Run tracking & Model versioning), Streamlit, REST API, Microservices

## 📁 Project Structure
```text
├── data/                  # Data directories (Ensure raw data is .gitignored)
├── notebooks/             # Exploratory Data Analysis (EDA) & Model Benchmarking
├── src/
│   ├── ingestion/         # Kafka streaming consumer & producer scripts
│   ├── features/          # Target encoding, SMOTE, and graph feature engineering
│   ├── models/            # Model training, inference pipelines, and MLflow logging
│   └── app/               # Streamlit UI dashboard and REST API endpoints
├── requirements.txt       # Project dependencies
└── README.md              # Project documentation
```

## 📊 Methodology & Model Benchmarking
1. **Exploratory Data Analysis (EDA):** Analyzed behavioral footprints, transaction velocities, and relational nodes.
2. **Imbalance Resolution:** Mitigated severe target label imbalance (genuine vs. fraudulent transactions) by implementing a robust mix of SMOTE and strategic target encoding.
3. **Graph Topology:** Used `NetworkX` to model accounts as nodes and transactions as edges, passing structural embeddings directly into our classifiers.
4. **Experimentation:** Monitired all baseline models with `MLflow`. 

| Model | Accuracy | Precision | Recall | F1-Score |
| :--- | :---: | :---: | :---: | :---: |
| **Random Forest** | 91.2% | 89.5% | 88.0% | 88.7% |
| **XGBoost** | 93.1% | 91.0% | 90.2% | 90.6% |
| **CatBoost + GNN Ensembled** | **94.0%** | **92.4%** | **91.8%** | **92.1%** |

## ⚙️ Installation & Usage

### 1. Clone the Repository
```bash
git clone https://github.com[your-username]/[your-repo-name].git
cd [your-repo-name]
```

### 2. Set Up Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
pip install -r requirements.txt
```

### 3. Start the Infrastructure (Kafka & Redis)
*(Include your docker-compose or local startup commands here if applicable)*

### 4. Run the Live Streamlit Dashboard
```bash
streamlit run src/app/app.py
```

## 📌 Performance Metrics Summary
The model deployment configuration effectively 
