
## Application Screenshots

### Login Page
![IT Help Desk Login](screenshots/login.png)

### Registration Page
![IT Help Desk Registration](screenshots/registration.png)

### Employee Dashboard
![Employee Dashboard](screenshots/employee-dashboard.png)

### Technician Dashboard
![Technician Dashboard](screenshots/technician-dashboard.png)

### Administrator Dashboard
![Administrator Dashboard](screenshots/admin-dashboard.png)

### Available Support Tickets
![Available Tickets](screenshots/available-tickets.png)

### Assigned Tasks
![Assigned Tasks](screenshots/assigned-tasks.png)

### Notification Centre
![Notifications](screenshots/notifications.png)


# IT Help Desk Management System

A web-based IT Help Desk Management System developed using **Python and Django** to streamline IT support operations, manage technical issues, and improve communication between employees, IT technicians, and administrators.

The system provides a centralized platform where employees can submit support requests, technicians can manage and resolve assigned tasks, and administrators can oversee the entire support process.

---

## Project Overview

The IT Help Desk Management System is designed to make technical support more organized, accessible, and efficient.

It provides three main user workspaces:

- **Employees:** Submit IT support tickets and track their progress.
- **IT Technicians:** View available tickets, accept support tasks, and resolve technical issues.
- **Administrators:** Manage users, approve technicians, monitor tickets, and oversee system activities.

---

## Features

### 1. Employee Module

- Employee registration and login.
- Personalized employee dashboard.
- Submit IT support tickets.
- View and track submitted tickets.
- Monitor ticket status and priority.
- View assigned technician information.
- Receive notifications about ticket activities.
- View resolution notes.
- Submit feedback and rate completed support requests.
- Update personal information and contact details.
- Upload and update profile photographs.

### 2. IT Technician Module

- Technician registration and administrator approval.
- Personalized technician dashboard.
- View available unassigned support tickets.
- Accept available support requests.
- Manage assigned tasks.
- View ticket details and employee information.
- Record resolution notes.
- Mark tickets as resolved.
- Monitor assigned, open, in-progress, and resolved tickets.
- Receive notifications about support activities.
- Manage personal profile information and photographs.

### 3. Administrator Module

- Customized administrator dashboard.
- View total registered users.
- Monitor registered technicians.
- Review pending technician applications.
- Approve technician accounts.
- Monitor total support tickets.
- Track open, in-progress, and resolved tickets.
- View recent ticket activity.
- Manage employee and technician accounts.
- Manage support tickets.
- Access notification records.
- Review employee feedback.

### 4. Ticket Management

The system supports different ticket categories:

- Hardware
- Software
- Network
- Printer
- Account Access
- Other

Ticket priority levels:

- Low
- Medium
- High
- Critical

Ticket statuses:

- Open
- In Progress
- Resolved
- Closed

Technicians can accept available tickets, manage their assigned tasks, and provide resolution notes when completing support requests.

### 5. Notification System

- Notifications for support ticket activities.
- Read and unread notification tracking.
- Individual notification records.
- Unread notification counters.
- Direct links to related support tickets.

### 6. User Profile Management

- Update first name and last name.
- Update email address.
- Update phone number.
- Update department.
- Upload profile photographs.
- Display profile photographs in dashboard navigation.

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web application framework |
| SQLite | Database management |
| HTML5 | Page structure |
| CSS3 | Styling and responsive design |
| Pillow | Image processing and profile photographs |
| python-dotenv | Environment variable management |
| Git and GitHub | Version control and source code hosting |

---

## Project Structure

```text
IT-HELP-DESK/
│
├── accounts/
│   ├── migrations/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── dashboard/
│   ├── context_processors.py
│   ├── urls.py
│   └── views.py
│
├── notifications/
│   ├── context_processors.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── reports/
│
├── tickets/
│   ├── migrations/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── static/
│   └── css/
│       ├── admin.css
│       └── style.css
│
├── templates/
│   ├── accounts/
│   ├── admin/
│   ├── dashboard/
│   ├── notifications/
│   └── tickets/
│
├── media/                  # Uploaded files, created locally
│
├── .env                    # Local environment variables
├── .gitignore
├── manage.py
└── requirements.txt
```

---

## Installation and Setup

Follow these instructions to run the project locally.

### Prerequisites

Install the following:

- Python
- Git
- Visual Studio Code (recommended)

### 1. Clone the Repository

```bash
git clone https://github.com/atienosheena/IT-HELP-DESK.git
```

Navigate into the project directory:

```bash
cd IT-HELP-DESK
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Generate a Django secret key:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Create a `.env` file in the project root directory.

Add your generated secret key:

```text
DJANGO_SECRET_KEY=your_generated_secret_key
```

Keep your `.env` file private. Do not upload it to GitHub.

### 5. Apply Database Migrations

```bash
python manage.py migrate
```

### 6. Create an Administrator Account

```bash
python manage.py createsuperuser
```

Follow the prompts to create your administrator credentials.

### 7. Run the Development Server

```bash
python manage.py runserver
```

Open the application in your browser:

**Application:** http://127.0.0.1:8000/

**Administrator Portal:** http://127.0.0.1:8000/admin/

---

## User Roles and Access

| User Role | Access |
|---|---|
| Employee | Submit and track support tickets |
| IT Technician | Accept and resolve assigned tickets |
| Administrator | Manage users, technicians, tickets, and system activities |

**Technician approval:** Newly registered technician accounts require administrator approval before they can access the technician workspace. Employee accounts are activated automatically upon registration.

---

## Security and Configuration

The project uses environment variables to protect sensitive configuration values.

The `.gitignore` file excludes:

- Environment files.
- Local SQLite database.
- Uploaded profile photographs and media files.
- Python virtual environments.
- Cache and temporary files.

The project is configured for local development. Additional production security, database, hosting, and persistent media-storage configuration is required before public deployment.

---

## Project Repository

GitHub: https://github.com/atienosheena/IT-HELP-DESK

---

## Developer

Atieno Sheena Lorna

GitHub: [@atienosheena](https://github.com/atienosheena)

---

## Project Status

The IT Help Desk Management System has implemented employee, technician, and administrator workspaces, ticket management, notifications, profile management, and responsive dashboard interfaces.

Further improvements and enhancements can be added as the project evolves.