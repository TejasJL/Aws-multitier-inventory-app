# 📦 Manifest — Multi-Tier Inventory App on AWS

A 3-tier web application deployed entirely on **AWS Free Tier**, demonstrating a real-world separation of **Frontend**, **Backend**, and **Database** layers — the same architectural pattern used in production-grade systems.
<img width="1019" height="572" alt="image" src="https://github.com/user-attachments/assets/2ecec3f4-b7e2-40b2-966b-cc8a85a0aef5" />



🔗 **Live Demo:** http://capston3frontend.s3-website.ap-south-1.amazonaws.com

> ⚠️ Note: The backend (EC2) and database (RDS) are stopped when not actively demoed, to stay within AWS Free Tier limits. If the live link shows "Backend Offline," the EC2/RDS instances are currently paused — this is expected behavior for a free-tier personal project, not a bug.

---

## 🧭 Architecture

```
┌─────────────┐        HTTPS/HTTP         ┌──────────────────┐        SQL (PyMySQL)        ┌─────────────────┐
│   Frontend  │  ───────────────────────▶ │  Backend (EC2)   │  ──────────────────────────▶ │  Database (RDS) │
│  Amazon S3  │  ◀─────────────────────── │  Python + Flask  │  ◀────────────────────────── │  MySQL Engine   │
│ Static Host │        JSON Response       │  REST API        │         Query Results         │  Private Subnet │
└─────────────┘                            └──────────────────┘                              └─────────────────┘
   index.html                                  app.py (Flask)                                 capstone_db.items
```

**Request flow:**
1. User opens the S3-hosted website.
2. Frontend JavaScript calls REST endpoints (`/api/health`, `/api/items`) over HTTP.
3. Flask app on EC2 receives the request and queries the RDS MySQL database via PyMySQL.
4. RDS returns query results to Flask, which responds with JSON.
5. Frontend updates the UI live — no page reload.

See [`architecture-diagram.png`](./architecture-diagram.png) for the visual diagram.




---

## 🧰 Tech Stack & AWS Services

| Layer | Technology | AWS Service |
|---|---|---|
| Frontend | HTML, CSS, JavaScript | Amazon S3 (Static Website Hosting) |
| Backend | Python, Flask, PyMySQL | Amazon EC2 (t2.micro, Amazon Linux 2023) |
| Database | MySQL | Amazon RDS (db.t3.micro) |
| Region | — | ap-south-1 (Mumbai) |

---

## ✨ Features

- **Live CRUD operations** — add and view inventory items in real time
- **Live backend health check** — frontend polls `/api/health` every 10 seconds and shows a pulsing online/offline indicator
- **3-tier separation of concerns** — frontend, backend, and database are independently deployable and scalable
- **Network-level security** — RDS is in a private security group, reachable only from the backend EC2 instance, never directly from the internet
- **Persistent backend service** — Flask app runs as a `systemd` service on EC2, auto-restarting on failure or reboot
- **Zero-cost deployment** — built entirely within AWS Free Tier limits

---

## 🔐 Security Practices Implemented

- RDS database has **no public access** — only the backend EC2 security group can reach port 3306
- SSH access to EC2 is restricted (not left open to `0.0.0.0/0` for management access)
- Database credentials are kept server-side only (never exposed to frontend/browser)
- CORS is explicitly configured on the Flask backend

---

## 📂 Repository Structure

```
aws-multitier-inventory-app/
├── frontend/
│   └── index.html              # Static frontend (hosted on S3)
├── backend/
│   └── app.py                  # Flask REST API (runs on EC2)
├── architecture-diagram.png    # Visual system architecture
└── README.md
```

---

## ⚙️ How It Was Deployed

1. **Database (RDS):** Created a MySQL `db.t3.micro` instance (Free Tier), disabled public access, restricted inbound access to the backend's security group only.
2. **Backend (EC2):** Launched a `t2.micro` Amazon Linux instance, installed Python/Flask/PyMySQL, wrote a REST API connecting to RDS, and ran it as a persistent `systemd` service.
3. **Frontend (S3):** Built a static HTML/CSS/JS interface and hosted it via S3 Static Website Hosting, calling the EC2 backend's public IP over REST.

---

## ▶️ Running This Project Locally / Redeploying

1. Clone this repo
2. Update the `API` constant in `frontend/index.html` to point to your EC2 instance's public IP
3. Deploy `backend/app.py` on an EC2 instance with Python, Flask, PyMySQL installed, and update `db_config` with your own RDS endpoint/credentials
4. Upload `frontend/index.html` to an S3 bucket with static website hosting enabled

---

## 🎯 Project Purpose

This project was built as a capstone to demonstrate practical, hands-on understanding of:
- Multi-tier application architecture
- AWS core compute, database, and storage services
- REST API design with Python/Flask
- Cloud security fundamentals (network isolation, least-privilege access)
- Cost-conscious cloud deployment using Free Tier resources

---

## 👤 Author

Tejas
