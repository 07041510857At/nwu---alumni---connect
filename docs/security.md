# Security Measures - NWU Alumni Connect - Group 11

**Member: danfulani17 - Security Lead (C4)**

## C4 Security Implementation

1. **Authentication**
   - Passwords hashed with bcrypt
   - JWT tokens for session management
   - 2FA optional for alumni verification

2. **Authorization**
   - Role-based: Admin, Alumni, Guest
   - Only verified NWU matric numbers can register

3. **Data Protection**
   - HTTPS enforced
   - SQL Injection prevention (Prepared Statements)
   - XSS prevention (Input sanitization)

4. **Privacy**
   - Alumni can hide contact details
   - GDPR compliant data handling

**Group 11 - Topic 9**