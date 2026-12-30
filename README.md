# 🏠 RentFlow

**A Rental Management & Automation System**

RentFlow is a property-management system designed to simplify rental operations for landlords managing multiple properties. It centralises tenant records, rent tracking, payment records, maintenance requests and reporting while introducing automation to reduce manual administrative work.

The project focuses on building a secure, reliable backend system that handles rental data and financial records accurately.

## 🎯 Problem Statement

Managing rental properties manually can become difficult as the number of tenants and properties increases.

Landlords often rely on spreadsheets, notebooks and manual communication to:
- Track tenants and rental agreements.
- Monitor monthly rent payments.
- Identify overdue payments.
- Send payment reminders.
- Record maintenance requests.
- Generate monthly financial reports.

These processes are time-consuming and can lead to missed payments, duplicate records and poor financial visibility.

**RentFlow aims to solve these challenges through centralised data management, workflow automation and security controls.**

## ✨ Planned Features

### 1. Property & Tenant Management
- Register and manage multiple properties.
- Maintain tenant information and rental records.
- Track tenant occupancy and rental agreements.

### 2. Rent & Payment Tracking
- Track monthly rent obligations.
- Record payments manually.
- Monitor outstanding balances.
- Flag overdue payments.
- Generate payment receipts.

### 3. Automation
- Automated rent-due reminders.
- Overdue payment notifications.
- Automated receipt generation.
- Scheduled monthly reports.

### 4. Maintenance Management
- Create maintenance requests.
- Assign maintenance tasks.
- Track request status and completion.

### 5. Reporting & Analytics
- Monthly rental income summaries.
- Outstanding payment reports.
- Tenant payment histories.
- Property-level rental performance.

## 🔐 Security Features

Security is a core engineering consideration in RentFlow.

Planned security controls include:

- Password hashing for secure credential storage.
- Authentication and role-based access control (RBAC).
- Tenant data isolation.
- Input validation and sanitisation.
- Protected financial records.
- Audit logs for tracking important actions.
- Duplicate-payment prevention.
- Database transactions for financial operations.
- Environment-based configuration for sensitive credentials.

Sensitive configuration files such as `.env` will never be committed to version control.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| PostgreSQL | Relational database |
| SQL | Database queries and management |
| Git & GitHub | Version control |

## 🏗️ Architecture

RentFlow follows a **Modular Monolith Architecture**.

The application is organised into independent modules with clearly defined responsibilities while operating within a single backend application.

### Project Structure

```text
RentFlow/
│
├── backend/
│   ├── app/
│   │   ├── api/             # API endpoints and routes
│   │   ├── core/            # Configuration and security
│   │   ├── models/          # Database models
│   │   ├── schemas/         # Request and response schemas
│   │   ├── services/        # Business logic
│   │   ├── repositories/    # Database operations
│   │   ├── automation/      # Scheduled tasks and workflows
│   │   └── db/              # Database configuration
│   │
│   ├── tests/               # Automated tests
│   ├── alembic/             # Database migrations
│   ├── requirements.txt
│   └── .env.example
│
├── docs/                    # Technical documentation
├── scripts/                 # Utility scripts
│
├── README.md
└── .gitignore
```

## ⚙️ Getting Started

### Prerequisites

- Python 3.10+
- PostgreSQL
- Git

### 1. Clone the repository

```bash
git clone https://github.com/chabuangelamalama/RentFlow.git

cd RentFlow
```

### 2. Set up a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows PowerShell**
```powershell
.\venv\Scripts\Activate.ps1
```

**Linux / macOS**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r backend/requirements.txt
```

### 4. Configure environment variables

Create a `.env` file using `.env.example` as a reference.

Configure the required database connection and application settings.

### 5. Run the application

Once the application entry point and database configuration are implemented:

```bash
uvicorn app.main:app --reload
```

API documentation will be available at:

```text
http://127.0.0.1:8000/docs
```

## 🧪 Testing

The project will use automated tests to validate:

- Authentication and authorisation.
- Tenant access restrictions.
- Rent calculations and payment records.
- Duplicate-payment prevention.
- Database transaction integrity.
- Automated reminder workflows.

## 🗺️ Development Roadmap

- [x] Define project scope and requirements.
- [x] Establish modular backend architecture.
- [ ] Design PostgreSQL database schema.
- [ ] Implement database connectivity.
- [ ] Develop authentication and authorisation.
- [ ] Implement property and tenant management.
- [ ] Develop rent and payment tracking.
- [ ] Implement automation workflows.
- [ ] Add maintenance management.
- [ ] Develop reporting functionality.
- [ ] Implement comprehensive security testing.
- [ ] Deploy the application.

## 🔮 Future Improvements

- Mobile money payment integration.
- Advanced financial analytics.
- Tenant-facing portal.
- More advanced notification channels.
- Expanded property management capabilities.

## 👩🏽‍💻 Project Focus

RentFlow is a practical backend engineering project exploring:

- REST API development.
- Relational database design.
- SQL and transaction management.
- Workflow automation.
- Authentication and access control.
- Application security.
- Data integrity and reliability.

The goal is to build a system that solves a real-world administrative problem while demonstrating how secure backend systems are designed and developed.

---

**Built with Python, FastAPI and PostgreSQL.**

*Code. Build. Impact.*
