import React from "react";
import { Link, useNavigate } from "react-router-dom";
import {
  Box,
  Button,
  Container,
  CssBaseline,
  Grid,
  TextField,
  Typography,
} from "@mui/material";
import { mock_users } from "../mock-data/users";

const Login = () => {
  const [showErrorMessage, setShowErrorMessage] = React.useState(false);
  const [errorMessage, setErrorMessage] = React.useState("");
  const [email, setEmail] = React.useState("");
  const navigate = useNavigate();

  /**
   * Sets error message in state to be displayed
   *
   * @param message error message to be displayed
   */
  const displayError = (message: string) => {
    setShowErrorMessage(true);
    setErrorMessage(message);
  };

  /**
   * Validates a password string against a set of common security criteria.
   *
   * @param {string} password The password string to validate.
   * @returns {string | null} An error message string if validation fails,
   * or null if the password meets all required criteria.
   */
  const validatePasswordFormat = (password: string): string | null => {
    if (password.length < 8 || password.length > 16) {
      return "Password must be between 8 and 16 characters.";
    }
    if (!/[A-Z]/.test(password)) {
      return "Password must contain at least one uppercase letter.";
    }
    if (!/[a-z]/.test(password)) {
      return "Password must contain at least one lowercase letter.";
    }
    if (!/[0-9]/.test(password)) {
      return "Password must contain at least one number.";
    }
    if (!/[!@#$%^&*(),.?":{}|<>]/.test(password)) {
      return "Password must contain at least one symbol.";
    }
    return null;
  };

  /**
   * Validates password format and authenticates against MOCK_USERS.
   * Stores a simulated token in state upon success.
   *
   * @param email user input email
   * @param password user input password
   */
  const validateAndAuthenticate = (email: string, password: string) => {
    // Password format validation
    const passwordError = validatePasswordFormat(password);
    if (passwordError) {
      throw new Error(passwordError);
    }

    // Check if email exists
    const userByEmail = mock_users.find((u) => u.email === email);
    if (!userByEmail) {
      throw new Error("The email doesn't exist.");
    }

    // Password match check
    if (userByEmail.password !== password) {
      throw new Error("The email exists, but the password is incorrect.");
    }

    // Create Token and Save Session
    const simulatedToken = `${userByEmail.email}-${Date.now()}`;

    // Storing token and user info in localStorage (persistence)
    localStorage.setItem("userToken", simulatedToken);
    localStorage.setItem("userEmail", userByEmail.email);

    // Navigate to protected route
    navigate("/feed");
  };

  /**
   * Validates user inputs and attempts to log in
   *
   * @param event react event
   */
  const handleLogIn = (event: React.FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    setShowErrorMessage(false);

    const formData = new FormData(event.currentTarget);
    const password = formData.get("password");

    if (email.length === 0) {
      displayError("Error: The email field cannot be empty.");
      return;
    }
    if (!password) {
      displayError("Error: The password field cannot be empty.");
      return;
    }

    try {
      validateAndAuthenticate(email, password.toString());
    } catch (e) {
      if (e instanceof Error) {
        console.log(e);
        displayError(e.toString());
      } else {
        displayError("An unknown login error occurred.");
      }
    }
  };

  React.useEffect(() => {
    const checkSession = () => {
      const token = localStorage.getItem("userToken");
      const name = localStorage.getItem("userEmail");

      if (token && name) {
        console.log(`Restored session for ${name}`);
        // redirect if already logged in
        navigate("/feed");
      }
    };
    // check for a saved session immediately on load
    checkSession();
  }, [navigate]);

  return (
    <Grid
      container
      spacing={0}
      direction="column"
      alignItems="center"
      justifyContent="center"
    >
      <Container
        component="main"
        maxWidth="sm"
        sx={{
          borderRadius: 2,
          boxShadow:
            "0 10px 25px rgba(0, 0, 0, 0.25), 0 5px 10px rgba(0, 0, 0, 0.15)",
          padding: 2,
          backgroundColor: "white",
        }}
      >
        <CssBaseline />
        <Box
          sx={{
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
          }}
        >
          <Typography component="h1" variant="h5">
            Log In
          </Typography>
          <Typography
            color="error"
            variant="body1"
            sx={{
              marginTop: 1,
              display: `${showErrorMessage ? "block" : "none"}`,
            }}
          >
            {errorMessage}
          </Typography>
          <Box
            component="form"
            onSubmit={handleLogIn}
            noValidate
            sx={{ mt: 1 }}
          >
            <TextField
              margin="normal"
              required
              fullWidth
              id="email"
              label="Email"
              name="email"
              autoComplete="email"
              autoFocus
              onChange={(e) => setEmail(e.target.value)}
            />
            <TextField
              margin="normal"
              required
              fullWidth
              name="password"
              label="Password"
              type="password"
              id="password"
              autoComplete=" password"
            />
            <Button
              type="submit"
              fullWidth
              variant="contained"
              sx={{ mt: 3, mb: 2 }}
              color="primary"
            >
              Log In
            </Button>
            <Grid container>
              <Grid>
                <Typography
                  sx={{ display: "inline", mr: 1 }}
                  variant="subtitle1"
                >
                  Forgot password?
                </Typography>
                <Link to="/register">{"Reset Password"}</Link>
              </Grid>
            </Grid>
          </Box>
        </Box>
      </Container>
    </Grid>
  );
};

export default Login;
