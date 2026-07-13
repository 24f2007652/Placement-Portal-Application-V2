# Placement Portal Application V2

Placement Portal Application V2 is a full-stack placement management system for institutes, companies, and students. It is designed to replace manual spreadsheet-based coordination with a centralized platform for registrations, approvals, placement drives, applications, offer letters, reminders, and reports.

The backend is built with Flask, Flask-RESTful, JWT authentication, SQLAlchemy, Celery, Redis caching, and Flask-Mail. The frontend is a Vue 3 + Vite application that consumes the backend APIs.

## Key Features

- Role-based access for Admin, Company, and Student users
- JWT-based login and registration flows
- Admin dashboard for reviewing companies, students, placements, and applications
- Company dashboard for managing company profile, placement drives, and application status
- Student dashboard for browsing placements and tracking applications
- Resume upload and offer letter upload support
- Student application export to CSV with background job status tracking
- Approval and blacklist controls for companies, students, and placements
- Cached dashboard responses for better performance
- Automated email reminders, daily reminders     and monthly reporting through Celery beat

## User Roles

### Admin

- Views all companies, students, placements, and applications
- Approves or rejects company registrations
- Blacklists or restores companies
- Blacklists or restores students
- Blacklists or restores placements
- Sees summary counts for the admin dashboard

### Company

- Registers and logs in as a company user
- Views company dashboard and application statistics
- Creates placement drives (for approved companies only)
- Updates placement visibility and status
- Reviews student applications
- Adds feedback, interview dates, and offer letters for applications

### Student

- Registers and logs in as a student user
- Uploads a resume during registration
- Views eligible placements and application history
- Applies to placements
- Updates profile details and resume later
- Exports application history as CSV
- Tracks export job state

## Backend Architecture

### Main API resources

- `/home` - home message
- `/login` - login endpoint
- `/student` and `/student/<student_id>` - student dashboard and admin student view/update
- `/admin` and `/admin/company/<company_id>` - admin dashboard and company approval management
- `/company` and `/company/<company_id>` - company dashboard and admin blacklist management
- `/student_register` - student signup
- `/company_register` - company signup
- `/placement` and `/placement/<placement_id>` - placement management
- `/application` and `/application/<application_id>` - application management
- `/student/export/<student_id>` - trigger CSV export for a student
- `/student/export/status/<task_id>` - check CSV export job status

### File upload endpoints

- `/uploads/resumes/<filename>` - serve student resumes
- `/uploads/offer_letters/<filename>` - serve offer letters
- `/download/uploads/offer_letters/<filename>` - download offer letters as attachments

### Data model highlights

- `User` stores authentication details and role
- `Admin`, `Company`, and `Student` are role-specific profile tables
- `Job_position` stores the role title, salary, and description for a placement
- `Placement` stores eligibility rules, deadlines, joining dates, and active/blacklist state
- `Application` stores application status, feedback, interview date, offer letter link, and blacklist state

## Celery Jobs

The backend uses Celery with Redis for asynchronous work and scheduled tasks. Beat schedules are configured to run at 9:00 AM unless otherwise noted.

### Daily student reminder

- Task: `tasks.daily_reminder.send_daily_reminder`
- Schedule: every day at 9:00 AM
- Purpose: emails every student a list of current placement application deadlines

### Interview reminder

- Task: `tasks.interview_reminder.interview_reminder`
- Schedule: every day at 9:00 AM
- Purpose: emails students who have a shortlisted application with an interview scheduled for tomorrow

### Monthly admin report

- Task: `tasks.monthly_report.send_monthly_report`
- Schedule: on the 1st day of every month at 9:00 AM
- Purpose: emails the admin a report with counts for applications, shortlisted students, pending applications, rejected applications, and placements conducted in the previous month

### CSV export job

- Task: `tasks.generate_csv_report.generate_csv_report`
- Triggered from the student export endpoint
- Purpose: generates a CSV file for the selected student's application history and emails it as an attachment
- Status can be checked through the export status API using the Celery task id

## Authentication And Caching

- Authentication uses JWT access tokens
- Caching is configured with RedisCache
- Dashboard responses for admin, company, and student are cached for 120 seconds
- Cache is cleared after profile, placement, application, or approval updates so users see fresh data

## Default Admin Account

The backend creates a default admin account automatically if one does not already exist.

- Email: `admin@placement.com`
- Password: `admin123`

## Technology Stack

### Backend

- Flask
- Flask-RESTful
- Flask-JWT-Extended
- Flask-SQLAlchemy
- Flask-Mail
- Flask-Caching
- Celery
- Redis
- SQLite

### Frontend

- Vue 3
- Vite
- Vue Router
- Axios
- HTML
- Bootstrap

## Project Structure

- `backend/` - Flask API, database models, Celery jobs, and services
- `frontend/` - Vue application
- `backend/uploads/resumes/` - uploaded student resumes
- `backend/uploads/offer_letters/` - uploaded offer letters
- `backend/uploads/exports/` - generated CSV exports

## Setup

### Prerequisites

- Python 3.10+
- Node.js 20+
- Redis running locally on `localhost:6379`

### Backend

1. Create and activate a Python virtual environment.
2. Install backend dependencies.
3. Set the following environment variables:

```env
mail_username=your_email@gmail.com
mail_password=your_app_password
BROKER_URL=redis://localhost:6379/0
RESULT_BACKEND=redis://localhost:6379/1
```

4. Start the Flask backend.

The backend initializes the database on startup and creates the default admin account if needed.

### Frontend

From the `frontend/` folder:

```bash
npm install
npm run dev
```

Build for production with:

```bash
npm run build
```

## Notes

- Student resume uploads are stored in `backend/uploads/resumes/`.
- Offer letters are stored in `backend/uploads/offer_letters/`.
- CSV exports are written to `backend/uploads/exports/` and then emailed to the student.
- The backend currently uses SQLite, so the local database file is created automatically when the app starts.

## Frontend Scripts

The frontend package includes:

- `npm run dev` - start the Vite development server
- `npm run build` - create a production build
- `npm run preview` - preview the built app
- `npm run format` - format Vue source files

## License

This project is currently distributed under the terms of the repository `LICENSE` file.