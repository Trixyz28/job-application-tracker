# Working History

## General Preparation

- [x] Read FastAPI tutorial (https://fastapi.tiangolo.com/tutorial/first-steps/).
- [ ] Review concepts related to HTTP and REST: GET / POST / PUT (create or replace a resource at a URI) / PATCH (partially modify a resource) / DELETE. REST-style is more oriented to resources, and the specific operation depends on the chosen HTTP method. Idempotent methods: GET, PUT, DELETE (executing them multiple times produces the same final effect on server).


## Step 1: Project Scope

**requirements.md**:
- [x] Define objectives of the project, preliminary schema of entities, and relevant considerations.
- [x] Define basic functionalities and types of variables. (Functional requirements: tasks of the system. Non-functional requirements: characteristics / conditions / constraints of the system.)
- [x] Define specifications and state transitions.

**design.md**:
- [x] Define the technology stack to use for the project.
- [x] Define the architecture of the system.
- [x] Design the database.
- [x] Set up the structure of the project.

The project structure tree could be retrieved automatically. 

```sh
sudo apt install tree # install tree

tree -a # execute the command (various parameters available, e.g. tree -a -L 3 -I '.git|node_modules|.venv|__pycache__')
```

- [x] Design basic APIs.

## Step 2: Project Setup

- [x] Update WSL and Ubuntu -> adopted version: 26.04 LTS (with Python 3.14.4)
- [x] Keep the project in Linux environment (to activate with ```code . ```).

### Backend Setup

- [x] Initialize backend FastAPI project with uv: 
```sh
uv init --no-package --python 3.14
uv add "fastapi[standard]"
```
- [x] Check that Python extension is installed in VS Code, and select Python interpreter.
- [x] Turn on local server: ```uv run fastapi dev app/main.py``` and check basic functionalities (/docs, /redo, /openapi.json) in browser. Swagger UI allows to send requests to APIs before completing the frontend implementation. Another way to test relies on ```curl```, such as ```curl (-i) http://localhost:8000/health```. 

At this point the client interacts with **Uvicorn** (ASGI web server receiving requests on port 8000) with HTTP requests / responses, and Uvicorn communicates through ASGI interface with the web application framework **FastAPI**, which handles routing, request validation, response serialization and error handling. 

- [x] Introduce **Pydantic** to define data models through classes and type hints. 

## Step 3: Backend Development

- [x] Start with Applications.

- [ ] Organize endpoints with APIRouter: create group of endpoints in app/routers/applications.py, import it in app/main.py, and include it after instantiation of FastAPI application.
(To be completed later)

- [ ] Define data schemas in app/schemas/applications.py and import them in app/routers/applications.py. Add schemas as response_model to endpoints.

- [x] Extra: compare between action-oriented (URL defines action), body-based dispatch (action in request body, application logic or RPC library sort the operations) and REST (action in HTTP method) approaches. In action-oriented and REST, the operations are sorted by the framework.







