# ☁️ CloudOps AI — Intelligent Cloud Cost & Resource Optimiser

> Analyze cloud resource usage, identify waste, and get AI-powered recommendations to cut costs and right-size your infrastructure.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square&logo=python)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=flat-square&logo=docker)
![OpenShift](https://img.shields.io/badge/Red%20Hat-OpenShift-EE0000?style=flat-square&logo=redhat)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=flat-square)

---

## 📌 Overview

**CloudOps AI** is an intelligent cloud resource optimization system that helps engineering teams gain full visibility into their cloud costs and infrastructure utilization. It detects underutilized resources, forecasts usage trends, and recommends concrete actions to improve efficiency — reducing cloud bills without sacrificing performance.

---

## 💡 Problem

Cloud costs are opaque. Teams overprovision out of fear, and unused resources silently drain budgets:
- Idle VMs and containers running 24/7
- Over-allocated memory and CPU that's never fully used
- Expensive instances where cheaper alternatives would suffice

CloudOps AI surfaces these inefficiencies automatically.

---

## 🚀 Features

- 📊 **Resource Usage Analysis** — CPU, memory, storage, and network utilization metrics
- 🔍 **Idle Resource Detection** — Flags VMs, containers, and storage with < N% utilization
- 📉 **Cost Breakdown Dashboard** — Visual cost allocation by service, team, and region
- 💡 **Optimization Recommendations** — Right-sizing, instance type changes, scheduling suggestions
- 📈 **Usage Forecasting** — Predict next 30-day spend based on historical trends
- ⚙️ **Scaling Action Suggestions** — Recommend auto-scaling policies for variable workloads
- 🐳 **Docker & OpenShift Ready** — Containerized deployment

---

## 🧠 Tech Stack

| Component | Technology |
|---|---|
| Language | Python 3.10+ |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Plotly |
| ML / Forecasting | Scikit-learn, statsmodels |
| Container Platform | Docker, Red Hat OpenShift |
| Cloud APIs | AWS Boto3 / GCP SDK / Azure SDK (pluggable) |
| Dashboard | Streamlit |

---

## 📂 Project Structure

```
cloudops-ai/
│
├── src/
│   ├── collector.py          # Cloud metrics collector (AWS/GCP/Azure)
│   ├── analyzer.py           # Resource utilization analysis engine
│   ├── recommender.py        # Cost optimization recommendation engine
│   ├── forecaster.py         # Usage and cost forecasting
│   └── reporter.py           # Generate optimization reports
│
├── dashboard/
│   └── app.py                # Streamlit dashboard
│
├── scripts/
│   ├── run_analysis.py       # CLI entry point
│   └── simulate_data.py      # Simulate cloud resource data for demo
│
├── docs/
│   └── architecture.md       # System design documentation
│
├── Dockerfile
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup & Usage

```bash
# Clone the repo
git clone https://github.com/AADIGARG0783/cloudops-ai.git
cd cloudops-ai

# Install dependencies
pip install -r requirements.txt

# Simulate cloud data (no cloud account needed for demo)
python scripts/simulate_data.py

# Run the analysis
python scripts/run_analysis.py

# Launch the dashboard
streamlit run dashboard/app.py
```

### Docker

```bash
docker build -t cloudops-ai .
docker run -p 8501:8501 cloudops-ai
```

### OpenShift

```bash
oc new-app cloudops-ai
oc expose svc/cloudops-ai
```

---

## 📊 Sample Output

```
☁️  CloudOps AI — Resource Optimization Report
============================================
Total Resources Scanned : 142
Idle Resources Detected : 37 (26%)
Potential Monthly Savings: $4,820 USD

Top Recommendations:
  1. Downsize ec2-prod-worker-03 (t3.xlarge → t3.medium) → Save $180/mo
  2. Delete unattached EBS volume vol-0abc123 (120 GB) → Save $12/mo
  3. Enable auto-scaling on api-server cluster → Save $340/mo
  4. Switch RDS instance to reserved pricing → Save $890/mo
```

---

## 🔮 Roadmap

- [ ] Live AWS/GCP/Azure cloud API integration
- [ ] Slack / email alerting for cost anomalies
- [ ] Kubernetes (K8s) resource optimization module
- [ ] Multi-cloud unified cost view
- [ ] LLM-powered natural language cost queries ("Why did my bill spike in March?")

---

## 👤 Author

**Aadi Garg**  
B.Tech CSE — SRM Institute of Science and Technology  
[LinkedIn](https://linkedin.com/in/aadigarg) · [GitHub](https://github.com/AADIGARG0783)

---

## 📄 License

MIT License
