import React from "react";
import { useNavigate } from "react-router-dom";
import { Box, Button, Container, Grid, Typography } from "@mui/material";

const Welcome = () => {
  const [email, setEmail] = React.useState("");
  const navigate = useNavigate();

  /**
   * Handles the logout process:
   * Removes user session data from localStorage.
   * Navigates the user back to the login page ("/").
   */
  const handleLogout = () => {
    // Clear session data
    localStorage.removeItem("userToken");
    localStorage.removeItem("userEmail");
    console.log("Session cleared. Logging out.");

    // Redirect to login page
    navigate("/");
  };

  React.useEffect(() => {
    // Check for session and retrieve user email on mount
    const email = localStorage.getItem("userEmail");
    const token = localStorage.getItem("userToken");

    if (!email || !token) {
      // If session data is missing, redirect to login
      console.log("No valid session found. Redirecting to login.");
      navigate("/");
      return;
    }

    // If session is valid, set the email state
    setEmail(email);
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
        maxWidth="md"
        sx={{
          borderRadius: 2,
          boxShadow:
            "0 10px 25px rgba(0, 0, 0, 0.25), 0 5px 10px rgba(0, 0, 0, 0.15)",
          padding: 2,
          backgroundColor: "white",
        }}
      >
        <Box
          sx={{
            mt: 8,
            backgroundColor: "white",
            textAlign: "center",
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
          }}
        >
          <Typography
            component="h1"
            variant="h4"
            sx={{ mb: 4, color: "#4338ca" }}
          >
            Hello, {email}!
          </Typography>

          <Typography variant="body1" sx={{ mb: 2, color: "#4b5563" }}>
            This page confirms a successful login session.
          </Typography>

          <Button
            onClick={handleLogout}
            type="submit"
            fullWidth
            variant="contained"
            sx={{ mt: 3, mb: 2 }}
            color="primary"
          >
            Logout
          </Button>
        </Box>
      </Container>
    </Grid>
  );
};

export default Welcome;
