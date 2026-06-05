# Adaptive Deception Platform

A multi-service cybersecurity deception platform designed to detect, profile, and analyze attackers through SSH, FTP, and Web honeypots.

## Overview

The Adaptive Deception Platform is a defensive cybersecurity solution that emulates vulnerable services to attract attackers, collect intelligence, analyze behavior, and generate actionable threat reports.

The platform combines multiple honeypots with intelligence engines that perform:

- MITRE ATT&CK mapping
- Risk assessment
- Attacker persona classification
- IOC extraction
- Attack path generation
- Threat intelligence reporting

---

## Features

### Honeypots

- SSH Honeypot
- FTP Honeypot
- Web Honeypot

### Intelligence Engine

- Credential Capture
- Command Logging
- MITRE ATT&CK Mapping
- Risk Scoring Engine
- Attacker Persona Classification
- IOC Extraction
- Attack Graph Generation
- Threat Intelligence Reports

### Deception Features

- Adaptive SSH File Listings
- Dynamic Attacker Profiling
- Multi-Service Intelligence Correlation

### Dashboard

- Total Sessions
- Total Commands
- Captured Credentials
- Threat Intelligence Overview
- Session Replay
- Attack Event Monitoring

---

## System Architecture

```text
SSH Honeypot
FTP Honeypot
Web Honeypot
        │
        ▼
   FastAPI Backend
        │
        ▼
      SQLite
        │
 ┌──────┼──────┐
 ▼      ▼      ▼

MITRE  Risk  Persona
Engine Engine Engine

        │
        ▼

IOC Extraction
Attack Graph
Threat Reports

        │
        ▼

Dashboard
Technology Stack
Backend
Python
FastAPI
SQLAlchemy
SQLite
Honeypots
Paramiko (SSH)
Python Socket Programming (FTP)
Flask (Web)
Frontend
HTML
CSS
Jinja2 Templates
Security Frameworks
MITRE ATT&CK
Project Structure
adaptive-deception-platform/

├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── models/
│   │   ├── services/
│   │   └── database/
│   ├── templates/
│   └── main.py
│
├── honeypots/
│   ├── ssh/
│   ├── ftp/
│   └── web/
│
├── docs/
│   └── architecture.md
│
└── README.md
API Endpoints
Events
GET /events
POST /events
Commands
GET /commands
POST /commands
Personas
GET /persona/{session_id}
Intelligence
GET /intelligence/{session_id}
Reports
GET /report/{session_id}
Attack Graph
GET /attack-graph/{session_id}
Dashboard
GET /dashboard
Example Workflow
SSH Attack
Attacker
   ↓
SSH Login
   ↓
Credentials Captured
   ↓
Commands Logged
   ↓
MITRE Mapping
   ↓
Risk Assessment
   ↓
Persona Classification
   ↓
Threat Report
   ↓
Dashboard
Example Attacker Personas
Financial Hunter
Interested in:
payroll files
finance reports
salary data
Credential Hunter
Interested in:
passwords
account data
authentication files
Network Explorer
Interested in:
VPN data
network topology
router configurations
Recon Operator
Interested in:
host information
user enumeration
directory discovery
Future Enhancements
Docker Deployment
SIEM Integration
Email Alerting
PDF Report Generation
Real-Time Attack Monitoring
Machine Learning Based Profiling
Author
Vishal Nagarajan
Cybersecurity | AI | Deception Technologies
License
Educational and Research Use
```
