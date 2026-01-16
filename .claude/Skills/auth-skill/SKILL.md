---
name: auth-skill
description: Implement secure user authentication including signup, signin, password hashing, JWT tokens, and Better Auth integration.
---

# Auth Skill

## Instructions

1. **User Signup**
   - Collect and validate user credentials
   - Hash passwords using a strong algorithm (e.g., bcrypt or argon2)
   - Never store plaintext passwords

2. **User Signin**
   - Verify credentials securely
   - Prevent timing and brute-force attacks
   - Return appropriate auth responses

3. **Password Security**
   - Use salted password hashing
   - Enforce minimum password strength
   - Support password update flows

4. **JWT Authentication**
   - Issue short-lived access tokens
   - Sign tokens securely
   - Validate tokens on protected routes

5. **Better Auth Integration**
   - Follow Better Auth’s recommended setup
   - Centralize auth configuration
   - Avoid custom crypto or auth logic

## Best Practices
- Use HTTPS only
- Store secrets in environment variables
- Rotate keys and tokens regularly
- Keep auth logic isolated from business logic
- Fail securely with clear error handling

## Example Flow
```text
Signup → Hash Password → Store User
Signin → Verify Password → Issue JWT
Request → Validate JWT → Allow or Deny
