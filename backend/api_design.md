# SmartUni Backend API Design

## auth

POST /auth/login
POST /auth/refresh
POST /auth/logout
GET /auth/me

## schedules

GET /schedules/me # user schedule
GET /schedules/classroom/{classroom_id}
GET /schedules/empty?building=&start_time=&end_time=&min_capacity=

## classrooms

GET /classrooms/empty?building=&floor=&capacity=&has_nfc_reader=
GET /classrooms/{id}
POST /classrooms/{id}/nfc-unlock # unlock request

## parking

GET /parking/spots
GET /parking/spots/{id}
GET /parking/spots/search?zone=&status=&level=
POST /parking/spots/{id}/navigate

## notifications

GET /notifications
GET /notifications/{id}
POST /notifications/{id}/mark-read
POST /notifications/mark-all-read

## WebSocket

/ws/updates # auth token in query or header

# Event messages

parking_update: {"spot_id":"...","status":"occupied","updated_at":"..."}
notification: {"notification_id":"...","user_id":"...","title":"...","content":"..."}
