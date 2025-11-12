# Question C: Login Application (React & TypeScript)

This project is a single-page application built using React and TypeScript designed to simulate a secure login system. It implements client-side routing, user authentication state management, and strict field validation. The application leverages Material UI (MUI) for professional, modern styling.

## Solutions Files

The core components of the solution are located within the `src` directory:

| Syntax                | Description                                                                                                                                                 |
| --------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| File                  | Description                                                                                                                                                 |
| `App.tsx`             | Main Application Component. Determines the application's routing (`/login` or `/welcome`).                                                                  |
| `pages/Login.tsx`     | The login form component. Handles user input for email and password, validates the inputs against predefined rules, and processes the authentication logic. |
| `pages/Welcome.tsx`   | The dashboard component. Displays a welcome message and provides a logout button for the user to log out.                                                   |
| `mock-data/Users.tsx` | Contains the simulated user data (emails and passwords) used to verify credentials during the login process.                                                |

## Prerequisites

- Node.js (LTS recommended)
- npm or yarn

## Setup and Execution

1. **Install Dependencies**: Navigate to the project directory and install the required packages, including Material UI (MUI) libraries.

```
npm install
# or
yarn install
```

2. **Run the Application**: Start the development server.

```
npm run dev
# or
yarn dev
```

3. **Access the App**: The application will typically start on `http://localhost:5173` (or similar port). Open this URL in your browser.

### Building and Deployment Access

To create the optimized, bundled version for deployment (into the `dist` folder), run:

```
npm run build
# or
yarn build
```

The deployed version of this bundled application can be [visited here](https://steven-nguyen-login-app.netlify.app/).

## Validation Rules Implemented

The `Login.tsx` component enforces the following rules:

### Email Field

- Must not be empty.
- Must be a valid email format.
- Must exist in the `mock-data/Users.tsx` list.

### Password Field

- Must be between 8–16 characters.
- Must contain at least one:
  - Uppercase letter
  - Lowercase letter
  - Number
  - Symbol (special character)

An error message is displayed if the email exists but the password is incorrect, or if any field fails validation.
