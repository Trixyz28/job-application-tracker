# Job Application Tracker System - Design

## Technology Stack

 | Level | Technology | Purpose
 | ------ | ------ | ------ |
 | Dev Environment | Visual Studio Code | Development and debugging |
 | Operating Environment | WSL2 + Ubuntu 26.04 LTS | Linux-based development environment |
 | Version Control | Git + GitHub | Repository versioning and management |
 | Front-end | Vue.js 3 + TypeScript | Responsive user interface |
 | Back-end | Python + FastAPI | REST API and business logic |
 | Python Project Management | uv | Environment and dependency management |
 | Data Validation | Pydantic | API data validation and serialization |
 | Database | PostgreSQL | Data persistence |


 ## Architectural Design

 The system adopts a three-tier architecture with a clear separation of concerns:
 - **Presentation layer** handles data visualizations and user interactions.
 - **Application logic layer** supports the system's functionalities by processing client requests and operations. 
 - **Data layer** ensures data persistence.


Specifically, the system has a variety of components interacting among them. 


## Database Design
The Entity Relationship Diagram is reported.
```mermaid
erDiagram
    User ||--o{ Application : records
    Application ||--o{ ApplicationEvent : includes
```
(User 1 - 0..N Application, Application 1 - 0..N ApplicationEvent)

The logical model is:
- **User**(**ID**, Email, Nickname, Password)
- **Application**(**ID**, UserID, JobName, Company, Link, Status, Description)
- **ApplicationEvent**(**ID**, ApplicationID, Date, EventType, Annotation)

Foreign keys:
- Application.UserID -> User.ID
- ApplicationEvent.ApplicationID -> Application.ID



## API Design

The frontend communicates with the backend through HTTP requests. 

| Requirement | Method | Endpoint | Request schema | Response schema | Status Codes
| ------ | ------ | ------ | ------ | ------ | ------ |
| A1 - Register account | POST | ------ | ------ | ------ | ------ |
| A2 - Login | POST | ------ | ------ | ------ | ------ |
| A3 - Delete account | DELETE | ------ | ------ | ------ | ------ |
| A4 - Logout | POST | ------ | ------ | ------ | ------ |
| ------ | ------ | ------ | ------ | ------ | ------ |
| B1 - Create Application | POST | /applications | ApplicationCreate | ApplicationResponse | 201,422 |
| B2 - Retrieve Application | GET | /applications/{id} | -- | ApplicationResponse | 200,404,422 |
| B3 - Modify Application | PATCH | /applications/{id} | ------ | ------ | ------ |
| B4 - Delete Application | DELETE | /applications/{id} | ------ | ------ | ------ |
| B5 - Retrieve Application List | GET | /applications | -- | ApplicationResponse[] | 200 |
| ------ | ------ | ------ | ------ | ------ | ------ |
| C1 - Create Event | POST | 	/applications/{id}/events | ------ | ------ | ------ |
| C2 - Modify Event | POST | /applications/{id}/events/{event_id} | ------ | ------ | ------ |
| C3 - Delete Event | DELETE | ------ | ------ | ------ | ------ |
| C4 - Retrieve Event List | GET | ------ | ------ | ------ | ------ |
| ------ | ------ | ------ | ------ | ------ | ------ |
| D1 - Statistics | GET | /statistics | ------ | ------ | ------ |
| D2 - Filtering | GET | /applications?... | Query parameters | ApplicationResponse[] | 200,422 |




## Project Structure

The project repository contains both frontend and backend components, along with documentations. 

```text
job-application-tracker/
│
├── backend/
│   └── app/
│       ├── routers/    # Handle HTTP requests
│       └── schemas/    # Structure and validate exchanged data
│
├── frontend/
│
├── docs/
│   ├── requirements.md
│   ├── design.md
│   └── personal_working_history.md
│
├── .gitignore
└── README.md
```