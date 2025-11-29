# HKMU Language Center Activity Management System

## Introduction

This is an Activity Management System designed for HKMU Language Center. It has functions below:
#### For facilitator
- Login
- Event creation
- Event review
- Event modification

#### For student
- Login
- Check available event
- Event registration
- Registration check in
- Registration review


## Setup environment

Create a Conda env

```bash
conda create --name activity_management python=3.12
```

Activate the env

```bash
conda activate activity_management
```

Go to the ActivityManagement folder and install the required dependencies:

```bash
pip install -r requirements.txt
```

## Up and running

Start the uvicorn server on http://127.0.0.1:8000

```bash
uvicorn app.main:app
```

## Test cases

The system has no front-end, it can only be accessed via API. Some pre-configured data exists for testing purposes.
Swagger Interface: http://127.0.0.1:8000/docs

- Login
  - curl:
    ```bash
    curl -X 'POST' \
      'http://127.0.0.1:8000/auth/login?hkmu_id=s1391213&user_type=STUDENT' \
      -H 'accept: application/json' \
      -d ''
    ```
  - swagger:
    ![Login](./static/images/login.png "Login")
- Event creation
  - curl:
    ```bash
    curl -X 'POST' \
      'http://127.0.0.1:8000/event/save' \
      -H 'accept: application/json' \
      -H 'Content-Type: application/json' \
      -d '{
        "id": null,
        "title": "Thanksgiving Movie Day",
        "event_type": "MOVIE_DAY",
        "description_url": "https://www.hkmu.edu.hk/el/language-centre/",
        "event_start_time": "2026-11-29T19:47:11.230721",
        "event_end_time": "2026-11-29T20:47:11.230721",
        "location": "The Language Centre, A0411, 4/F, Block A, Main Campus",
        "facilitator_hkmu_id": "s1234567",
        "available_seats": 2,
        "registration_start_time": "2026-11-27T19:47:11.230721",
        "created_at": "2025-11-28T19:47:11.230834",
        "updated_at": "2025-11-28T19:47:11.230852",
        "created_by": "s1234567",
        "updated_by": null
    }'

    ```
  - swagger:
    ![Event creation](./static/images/event_creation.png "Event creation")
- Event review
  - curl:
    ```bash
    curl -X 'GET' \
      'http://127.0.0.1:8000/event/get_my_event?hkmu_id=s1234567' \
      -H 'accept: application/json'
    ```
  - swagger:
    ![Event review](./static/images/event_review.png "Event review")
- Event modification
  - curl:
    ```bash
    curl -X 'POST' \
      'http://127.0.0.1:8000/event/save' \
      -H 'accept: application/json' \
      -H 'Content-Type: application/json' \
      -d '{
        "id": 6,
        "title": "Christmas Movie Day",
        "event_type": "MOVIE_DAY",
        "description_url": "https://www.hkmu.edu.hk/el/language-centre/",
        "event_start_time": "2026-11-29T19:47:11.230721",
        "event_end_time": "2026-11-29T20:47:11.230721",
        "location": "The Language Centre, A0411, 4/F, Block A, Main Campus",
        "facilitator_hkmu_id": "s1234567",
        "available_seats": 2,
        "registration_start_time": "2026-11-27T19:47:11.230721",
        "created_at": "2025-11-28T19:47:11.230834",
        "updated_at": "2025-11-28T19:47:11.230852",
        "created_by": "s1234567",
        "updated_by": "s1234567"
    }'
    ```
  - swagger:
    ![Event modification](./static/images/event_modification.png "Event modification")
- Check available event
  - curl:
    ```bash
    curl -X 'GET' \
      'http://127.0.0.1:8000/event/get_available_event' \
      -H 'accept: application/json'
    ```
  - swagger:
    ![Check available event](./static/images/check_available_event.png "Check available event")
- Event registration
  - curl:
    ```bash
    curl -X 'POST' \
      'http://127.0.0.1:8000/registration/register?event_id=1&user_id=1' \
      -H 'accept: application/json' \
      -d ''
    ```
  - swagger:
    ![Event registration](./static/images/event_registration.png "Event registration")
- Registration check in
  - curl:
    ```bash
    curl -X 'POST' \
      'http://127.0.0.1:8000/registration/check_in?event_id=1&user_id=1' \
      -H 'accept: application/json' \
      -d ''
    ```
  - swagger:
    ![Registration check in](./static/images/registration_check_in.png "Registration check in")
- Registration review
  - curl:
    ```bash
    curl -X 'GET' \
      'http://127.0.0.1:8000/registration/get_my_registration?user_id=1' \
      -H 'accept: application/json'
    ```
  - swagger:
    ![Registration review](./static/images/registration_review.png "Registration review")

## Cleanup

Shut down the app

```bash
CTRL + C
```

Deactivate the evn

```bash
conda deactivate
```

Remove the evn

```bash
conda remove --name activity_management --all
```