# Google OAuth Setup Guide

## Overview

This guide explains how to set up Google OAuth authentication for the Reflex SurveyChat application.

## Prerequisites

1. A Google account
2. Access to the [Google Cloud Console](https://console.cloud.google.com/)

## Setup Steps

### 1. Create a Google Cloud Project (if you don't have one)

1. Go to the [Google Cloud Console](https://console.cloud.google.com/)
2. Click "Select a project" → "New Project"
3. Enter a project name (e.g., "surveychat-oauth")
4. Click "Create"

### 2. Enable Google+ API

1. In the Google Cloud Console, go to "APIs & Services" → "Library"
2. Search for "Google+ API" and enable it
3. Also enable "Google OAuth2 API" if available

### 3. Create OAuth 2.0 Credentials

1. Go to "APIs & Services" → "Credentials"
2. Click "Create Credentials" → "OAuth 2.0 Client IDs"
3. If prompted, configure the OAuth consent screen first:
   - Choose "External" user type
   - Fill in required fields:
     - App name: "SurveyChat"
     - User support email: your email
     - Developer contact information: your email
   - Add scopes: `openid`, `email`, `profile`
4. For Application type, select "Web application"
5. Add authorized redirect URIs:
   - `http://localhost:8000/api/v1/auth/google/callback` (for local development)
   - `https://yourdomain.com/api/v1/auth/google/callback` (for production)
6. Click "Create"
7. Copy the Client ID and Client Secret

### 4. Configure Environment Variables

Create or update your `.env` file in the `backend/2-reflex` directory:

```bash
# Google OAuth Settings
GOOGLE_CLIENT_ID=your_google_client_id_here
GOOGLE_CLIENT_SECRET=your_google_client_secret_here
GOOGLE_REDIRECT_URI=http://localhost:8000/api/v1/auth/google/callback
```

### 5. Update Redirect URI for Production

For production deployment, update the redirect URI in both:
1. Google Cloud Console credentials
2. Your production `.env` file

## How It Works

### Frontend Flow

1. User clicks "Sign in with Google" button
2. `AppState.google_login()` is called
3. System generates OAuth URL with security state parameter
4. Browser opens Google OAuth page
5. User authenticates with Google
6. Google redirects back to your callback URL with authorization code
7. Backend exchanges code for tokens and user info
8. User is logged in automatically

### Backend Integration

The OAuth flow expects a backend endpoint at `/api/v1/auth/google/complete` that:
1. Receives user info and Google tokens
2. Creates or finds the user account
3. Returns access and refresh tokens for your app

### Testing

For testing purposes, you can use the simulation method:

```python
# In your test or development code
app_state.oauth_in_progress = True
app_state.oauth_state = "test_state"
app_state.simulate_google_callback("test@example.com")
```

## Security Features

- ✅ CSRF protection via state parameter
- ✅ Secure token exchange
- ✅ Proper error handling
- ✅ OAuth state validation
- ✅ Thread-safe browser opening
- ✅ Comprehensive logging

## Troubleshooting

### "Google OAuth not configured" Error

- Ensure `GOOGLE_CLIENT_ID` and `GOOGLE_CLIENT_SECRET` are set in your `.env` file
- Make sure they're not set to the default placeholder values

### "Invalid OAuth state" Error

- This indicates a security issue or multiple OAuth flows
- Clear your OAuth state and try again
- Check for timing issues with state parameter generation

### Redirect URI Mismatch

- Ensure the redirect URI in Google Console exactly matches your environment variable
- Include protocol (`http://` or `https://`)
- Don't include trailing slashes unless they're in your actual endpoint

### Backend Connection Issues

- Ensure your backend is running and accessible
- Check that the `/api/v1/auth/google/complete` endpoint exists
- Verify API_URL environment variable is correct

## Production Considerations

1. **HTTPS Required**: Google OAuth requires HTTPS for production
2. **Domain Verification**: You may need to verify your domain
3. **Rate Limiting**: Implement rate limiting for OAuth endpoints
4. **Error Monitoring**: Monitor OAuth failures and errors
5. **Token Refresh**: Implement refresh token handling
6. **User Privacy**: Follow Google's branding guidelines

## Support

For issues with this implementation, check:
1. Console logs for detailed error messages
2. Test files for usage examples
3. The `AppState` class for available methods

All OAuth methods include extensive logging for debugging purposes. 