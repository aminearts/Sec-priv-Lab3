# Lab 3 – Access Control and Identity Management

**Module:** Security and Privacy (Medicine / Big Data) – Sétif 1 University
## Authors

| Family Name | First Name | Group|
|---|---|---|
| BOUKELKOUL | Mohamed Amine | G1
| SBAI | Hacen | G2

Python 3 simulations of the main access control, authentication, IAM and SSO/federation concepts. Standard library only, no dependencies. All users, passwords and keys are fake test data.

## Repository structure

```
.
├── ex1.py     # Access control models (DAC, RBAC, MAC, ABAC)
├── ex2.py     # Authentication (PBKDF2 password hashing + OTP / MFA)
├── ex3.py     # IAM menu program with roles and audit log
├── ex4.py     # SSO and federation (token + signed assertion)
├── Lab_3_Report_-_Access_Control_and_Identity_Management.docx
└── README.md
```

## Requirements

- Python 3.8+
- Standard modules only (hashlib, hmac, secrets, time, ...)

## Usage

```bash
python ex1.py
python ex2.py
python ex3.py    # interactive menu
python ex4.py
```

## Exercises

### Ex 1 – Access Control Models
| Model | Rule | Demo result |
| --- | --- | --- |
| DAC | Owner grants access | Bob denied, then can read (not write) after Alice's `grant_access`; Charlie cannot grant himself access |
| RBAC | Permissions come from the role | Student cannot edit grades (DENIED); Teacher can view grades (GRANTED) |
| MAC | Public=1, Confidential=2, Restricted=3; access if clearance >= label | Alice reads all; Charlie blocked from the exam; Bob only gets course material |
| ABAC | Role = Teacher, department = Computer Science, time 08:00–17:00 | Maths teacher at 10:00 and CS teacher at 22:00 are denied, while RBAC grants both |

### Ex 2 – Authentication Methods
- Password hashing: PBKDF2-HMAC-SHA256, random 16-byte salt, 600,000 iterations; only salt and hash are stored.
- OTP: 6 digits, single use, max 3 attempts.
- Wrong password, or an OTP that fails 3 times, gives Authentication FAILED; a reused code is rejected.

### Ex 3 – Identity and Access Management
- Menu-driven program with user and role dictionaries (users u001–u004).
- Tested: role change (Student to Teacher updates permissions), account deactivation ("Access denied: account is deactivated"), unknown user and invalid menu choice handling.
- Audit log of changes.

### Ex 4 – SSO and Federation
- Part A: SSO concepts (student, IdP = university login server, SPs = Moodle, library, student information system).
- Part B: one login, token accepted by Moodle and Library; missing, fake or expired token denied.
- Part C: federation between University A (IdP) and University B's library (SP). The assertion (user, issuer, audience, expiration) is signed with HMAC; unknown issuer, wrong audience, expiry and tampering are all rejected.

## Known limitations

- Ex 1: no check that a student only sees his own grades.
- Ex 2: the OTP is a random number printed on the same screen, with no separate channel and no expiry. It is not a real TOTP app.
- Ex 3: the audit log does not record who performed the action and is lost when the program closes.
- Ex 4: single program, no TLS, in-memory sessions, one shared secret key between both universities. Real systems use public/private keys, key protection, logout and replay protection.

## Report

Full answers to the lab questions are in the `.PDF` report on Moodle.
