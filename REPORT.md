# CSC4306 Project Report - Group 11
Topic: #9 Alumni Directory and Job Board - NWU Alumni Connect

## 1. Group Members
1. Almustapha Tajuddeen UG22CSC1021 - Backend app.py + Deployment
2. Miftahu Panda Ahmad UG22CSC1008 - Frontend jobs.html + directory.html
3. Umar Abdulhamid UG20CSC1062 - README + Tests
4. Zainab Nuhu Abdullahi UG22CSC1009 - Report + Validation
5. Usman Danfulani Ahmad UG22CSC1004 - Map + API Docs

## 2. Project Description
NWU Alumni Connect helps alumni find jobs, connect, and stay in touch. Admin posts jobs, Alumni apply and search directory.

## 3. Architecture
Frontend: HTML + CSS + JS fetch() AJAX
Backend: Python Flask REST API
Database: SQLite with 4 tables: users, alumni_profiles, jobs, applications
Hosting: Render Web Service

## 4. How C1-C8 Are Met
C1 REST API: /api/register, /api/login, /api/alumni, /api/jobs, /api/apply, /api/docs
C2 Database: 4 related tables with Foreign Keys
C3 Roles: admin + alumni, passwords hashed with Werkzeug generate_password_hash
C4 AJAX: jobs.html and directory.html use fetch() without page reload
C5 Security: Server validation, parameterised queries (no SQL injection), no secrets in code, input length limits
C6 Mobile: Responsive meta viewport, works on phone
C7 GitHub: One repo, 5 contributors, each committed
C8 Deployment: Public URL + Demo accounts

## 5. Advanced Features
A1 External Service: Leaflet/OpenStreetMap in map.html
A5 Swagger + Tests: /api/docs + test_app.py

## 6. Testing
Manual test: Register, Login as admin/alumni, Post job, Apply, Search directory
Automated test: python test_app.py - all 3 tests pass
Tested Live on Render on 4 Dec 2026: Admin login works, Jobs loaded via fetch(), Post Job works.

## 7. Challenges
Render Dockerfile conflict (Node vs Flask) - fixed by deleting Dockerfile and forcing Python render.yaml
Phone-only development - solved with GitHub mobile file-by-file

## 8. Demo Accounts
Admin: admin@nwu.edu.ng / Admin123!
Alumni: alumni@nwu.edu.ng / Alumni123!
Live URL: https://nwu-alumni-group-11-api.onrender.com
GitHub: https://github.com/07041510857At/nwu--alumni--connect
