# Job Application Tracker System - Requirement Analysis

## Introduction

For job seekers, the management of job applications could be complex due to the usage of different job searching platforms and websites, plus the need of tracking the status of each individual application. 

Hence, the objective of this system is to keep trace of all job applications in a centralized way, assisting the users in visualizing and organizing them effectively. 

In particular, the main goals of the job application tracker system are:
- The system shall allow the users to record a job application.
- The system shall allow the users to update the job application with new events, while retaining previous records. 
- The system shall allow the users to delete a job application. 
- The system shall allow the users to visualize their job applications.


## Entities

**User**
- Id (primary key): int
- Email: String
- Nickname: String
- Password: String

**Application**
- Id (primary key): int
- User_Id (foreign key)
- Job_Name: String
- Company: String
- Link: String
- Status: String
- Description: String

**ApplicationEvent**
- Id (primary key): int
- Application_Id (foreign key)
- Date: date
- Event_Type: String
- Annotation: String


## Functionalities

- Account
    - A1. Register an account
    - A2. Login into account
    - A3. Delete an existing account
    - A4. Log out of the account

- Job application
    - B1. Record a new job application
    - B2. Visualize an existing job application
    - B3. Modify an existing job application
    - B4. Delete an existing job application
    - B5. Visualize the list of job applications

- Application event
    - C1. Add a new event associated to the job application, updating its status if applicable
    - C2. Modify an existing event
    - C3. Delete an event associated to a job application
    - C4. Visualize the events associated with a job application in chronological order

- Other features
    - D1. Consult the overall status of applications with statistics / dashboards
    - D2. Filter job applications by name / company / status

- Non-functional requirements
    - NFR1. Users shall only be able to access and modify their own data
    - NFR2. User passwords shall not be stored in plain text
    - NFR3. The system shall provide a responsive interface for desktop and mobile devices.
    - NFR4. The system shall ensure referential integrity between entities





## Definitions

### Variable types

- Status of a **job application**
    - Starred: the user marks the job.
    - Applied: the user applies to that job.
    - Ongoing: the company contacted the user, and the selection procedure is ongoing.
    - Ended: the selection procedure ends.
    - Succeeded: the user obtains the offer for that job.


- Default types of **application events** (personalized types are accepted)
    - CV Submitted: the user submitted the CV.
    - Contact Received: the user received a contact from the company.
    - Interview Scheduled: an interview has been scheduled.
    - Interview Finished: the interview finished, and the user is waiting for a response.
    - Decision Received: the company communicated its final decision regarding the job application. 
    
    The sequence of events is not necessarily ordered.

### Specifications

When a job application record is created, its default status is set to "Starred" unless specified.
- The user could select that it has been a spontaneous contact from the recruiter. In this case, the first event created is "Contact Received"。
- At the moment of creation, the user could select that the CV has been submitted yet. If so, the "CV Submitted" event is created.

The application status can also be modified manually, independently of its associated events. Modifying or deleting an existing event does not automatically affect the application status.

Events that could modify the application status are:

 | Event Type | Initial Status | Final Status |
 | ------ | ------ | ------ |
 | CV Submitted | - / Starred | Applied |
 | CV Submitted | Ongoing | Ongoing |
 | Contact Received | - / Applied | Ongoing |
 | Decision Received | Applied / Ongoing | Ended / Succeeded |
 | Custom Event | Any | Unchanged by default |

### Application Status Transitions

```mermaid
stateDiagram-v2
    [*] --> Starred : Default
    [*] --> Applied : CV Submitted
    [*] --> Ongoing : Contact Received

    Starred --> Applied : CV Submitted
    Applied --> Ongoing : Contact Received

    Ongoing --> Ongoing : CV Submitted
    # Ongoing --> Ongoing : Interview Scheduled
    # Ongoing --> Ongoing : Interview Finished

    Applied --> Ended : Decision Received
    Applied --> Succeeded : Decision Received
    Ongoing --> Ended : Decision Received
    Ongoing --> Succeeded : Decision Received

    Ended --> [*]
    Succeeded --> [*]
```

The state diagram illustrates the status transitions triggered by the initialization of a job application record, and the creation of specific application events.















