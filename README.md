<!-- # Attendora – AI-Based Attendance Management System

Attendora is an AI-assisted attendance management application designed to simplify classroom attendance. It aims to reduce manual roll calls through face and voice recognition, while providing teacher and student portals for managing subjects and attendance records.

> **Project status:** Academic project / development in progress. The available features and workflows may vary as development continues.

## Live Demo

**Application:** https://attendora-main.streamlit.app/

## Features

- Teacher login, registration, and dashboard
- Student login and student dashboard
- Subject creation and management
- Student enrollment in subjects
- Classroom photo capture and upload for face-based attendance processing
- Voice-based attendance processing for students with enrolled voice data
- Attendance review and record management

## Application Screenshots

### 1. Home Page
The landing page provides separate entry points for students and teachers.

![Attendora Home Page](screenshots/home-page.png)

### 2. Login Page
The password-based login interface.

![Attendora Login Page](screenshots/login-page.png)

### 3. Teacher Dashboard
The teacher dashboard provides access to attendance, subject management, and attendance records.

![Teacher Dashboard](screenshots/teacher-dashboard.png)

### 4. Take Attendance
Teachers can select a subject, add classroom photos, and run the attendance workflows.

![Take Attendance](screenshots/take-attendance.png)

### 5. Manage Subjects
Teachers can create and manage subjects and share a class join code.

![Manage Subjects](screenshots/manage-subjects.png)

### 6. Attendance Records
The attendance records page displays recorded attendance by time and subject.

![Attendance Records](screenshots/attendance-records.png)

### 7. Face ID Login
The face-based login interface.

![Face ID Login](screenshots/face-id-login.png)

## Technology Stack

| Area | Technology |
|---|---|
| Programming language | Python |
| Web application | Streamlit |
| Database / Backend | Supabase (PostgreSQL) |
| Image handling | Pillow (PIL), NumPy |
| Face processing | Project face-recognition pipeline |
| Voice processing | Resemblyzer-based voice embeddings |

## Project Structure

```text
Attendora/
├── app.py
├── requirements.txt
├── README.md
├── screenshots/
│   ├── home-page.png
│   ├── login-page.png
│   ├── teacher-dashboard.png
│   ├── take-attendance.png
│   ├── manage-subjects.png
│   ├── attendance-records.png
│   └── face-id-login.png
└── src/
    ├── components/
    ├── database/
    ├── pipelines/
    ├── screens/
    └── ui/
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/sachin-tyagi80/Attendora.git
cd Attendora
```

### 2. Create and activate a virtual environment

**Windows PowerShell:**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Supabase credentials

Create a local `.streamlit/secrets.toml` file and add the Supabase credential names expected by `src/database/config.py`.

Example format (adjust the key names if your configuration file expects different names):

```toml
[supabase]
url = "YOUR_SUPABASE_PROJECT_URL"
key = "YOUR_SUPABASE_KEY"
```

Never commit `secrets.toml`, API keys, passwords, or other credentials to GitHub. Keep secrets local and use Streamlit Community Cloud Secrets for deployment.

### 5. Run the application

```bash
streamlit run app.py
```

The terminal will display the local application URL, usually `http://localhost:8501`.

## Database

Attendora uses Supabase with PostgreSQL. The application uses database entities such as:

- `teachers`
- `students`
- `subjects`
- `subject_students`
- `attendance_logs`

Ensure that your Supabase schema and relationships match the queries in `src/database/db.py`.

## Security Notes

- Never upload `.streamlit/secrets.toml` or real credentials.
- Rotate any key that may have been exposed.
- Avoid publishing private student information or biometric data.
- Configure appropriate Supabase Row Level Security (RLS) policies.

## Future Improvements

- Improve face and voice recognition accuracy in different classroom conditions.
- Strengthen attendance verification and duplicate-entry prevention.
- Add attendance reports, filters, and export options.
- Improve role-based access controls and database security.
- Deploy with secure configuration management.

## Contributors

**Group G219 – B.Tech CSE, GLA University, Mathura**

- Sachin Tyagi
- Aniket Gautam
- Shubham Nagar
- Govind Thakur
- Sudhanshu Kumar

**Project Supervisor:** Mr. Sanjeev Kumar

## License

No license has been specified yet. Contact the project contributors before reusing or distributing this project. -->




# Attendora -- AI-Based Attendance Management System

Attendora is an AI-assisted attendance management application designed
to simplify classroom attendance. It aims to reduce manual roll calls
through face and voice recognition, while providing teacher and student
portals for managing subjects and attendance records.

> **Project status:** Academic project / development in progress. The
> available features and workflows may vary as development continues.

## Live Demo

-   **Landing Page:** [Visit Attendora Website](https://attendora-landing-page.vercel.app)
-   **AI Attendance Application:** [Launch Attendora
    App](https://attendora-main.streamlit.app/)

> Replace `https://attendora-landing-page.vercel.app` with the actual deployed Vercel URL.

## Features

-   Teacher login, registration, and dashboard
-   Student login and student dashboard
-   Subject creation and management
-   Student enrollment in subjects
-   Classroom photo capture and upload for face-based attendance
    processing
-   Voice-based attendance processing for students with enrolled voice
    data
-   Attendance review and record management

## Application Screenshots

### 1. Home Page

The application home page provides separate entry points for students
and teachers.

![Attendora Home Page](screenshots/home-page.png)

### 2. Login Page

The password-based login interface.

![Attendora Login Page](screenshots/login-page.png)

### 3. Teacher Dashboard

The teacher dashboard provides access to attendance, subject management,
and attendance records.

![Teacher Dashboard](screenshots/teacher-dashboard.png)

### 4. Take Attendance

Teachers can select a subject, add classroom photos, and run the
attendance workflows.

![Take Attendance](screenshots/take-attendance.png)

### 5. Manage Subjects

Teachers can create and manage subjects and share a class join code.

![Manage Subjects](screenshots/manage-subjects.png)

### 6. Attendance Records

The attendance records page displays recorded attendance by time and
subject.

![Attendance Records](screenshots/attendance-records.png)

### 7. Face ID Login

The face-based login interface.

![Face ID Login](screenshots/face-id-login.png)

## Technology Stack

### AI Attendance Application

  Area                   Technology
  ---------------------- ------------------------------------
  Programming language   Python
  Web application        Streamlit
  Database / Backend     Supabase (PostgreSQL)
  Image handling         Pillow (PIL), NumPy
  Face processing        Project face-recognition pipeline
  Voice processing       Resemblyzer-based voice embeddings

### Landing Page

  Area         Technology
  ------------ -------------
  Backend      Flask
  Frontend     HTML5, CSS3
  Styling      CSS
  Deployment   Vercel

## Project Structure

### 1. AI Attendance Application

``` text
Attendora/
├── app.py
├── requirements.txt
├── README.md
├── screenshots/
│   ├── home-page.png
│   ├── login-page.png
│   ├── teacher-dashboard.png
│   ├── take-attendance.png
│   ├── manage-subjects.png
│   ├── attendance-records.png
│   └── face-id-login.png
└── src/
    ├── components/
    ├── database/
    ├── pipelines/
    ├── screens/
    └── ui/
```

### 2. Landing Page

The landing page is maintained as a separate Flask project.

``` text
Attendora-LandingPage/
├── static/
│   ├── css/
│   │   └── styles.css
│   └── img/
├── templates/
│   └── index.html
├── app.py
└── requirements.txt
```

The `venv/` directory is intentionally omitted because it is a local
virtual environment and should not be committed to GitHub.

## Getting Started

The following instructions are for the AI Attendance Application
repository.

### 1. Clone the repository

``` bash
git clone https://github.com/sachin-tyagi80/Attendora.git
cd Attendora
```

### 2. Create and activate a virtual environment

**Windows PowerShell:**

``` powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

``` bash
pip install -r requirements.txt
```

### 4. Configure Supabase credentials

Create a local `.streamlit/secrets.toml` file and add the Supabase
credential names expected by `src/database/config.py`.

Example format (adjust the key names if your configuration file expects
different names):

``` toml
[supabase]
url = "YOUR_SUPABASE_PROJECT_URL"
key = "YOUR_SUPABASE_KEY"
```

Never commit `secrets.toml`, API keys, passwords, or other credentials
to GitHub. Keep secrets local and use Streamlit Community Cloud Secrets
for deployment.

### 5. Run the application

``` bash
streamlit run app.py
```

The terminal will display the local application URL, usually
`http://localhost:8501`.

## Database

Attendora uses Supabase with PostgreSQL. The application uses database
entities such as:

-   `teachers`
-   `students`
-   `subjects`
-   `subject_students`
-   `attendance_logs`

Ensure that your Supabase schema and relationships match the queries in
`src/database/db.py`.

## Security Notes

-   Never upload `.streamlit/secrets.toml` or real credentials.
-   Rotate any key that may have been exposed.
-   Avoid publishing private student information or biometric data.
-   Configure appropriate Supabase Row Level Security (RLS) policies.

## Future Improvements

-   Improve face and voice recognition accuracy in different classroom
    conditions.
-   Strengthen attendance verification and duplicate-entry prevention.
-   Add attendance reports, filters, and export options.
-   Improve role-based access controls and database security.
-   Deploy with secure configuration management.

## Contributors

**Group G219 -- B.Tech CSE, GLA University, Mathura**

-   Sachin Tyagi
-   Aniket Gautam
-   Shubham Nagar
-   Govind Thakur
-   Sudhanshu Kumar

**Project Supervisor:** Mr. Sanjeev Kumar

## License

No license has been specified yet. Contact the project contributors
before reusing or distributing this project.
