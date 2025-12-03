// API Configuration
// Automatically uses the same domain in production, localhost in development

const API_BASE_URL = process.env.REACT_APP_API_URL || (() => {
  if (process.env.NODE_ENV === 'production' || window.location.hostname !== 'localhost') {
    // In production or on any non-localhost domain, use relative path
    return '/api';
  } else {
    // In development on localhost, use http://localhost:5000/api
    return 'http://localhost:5000/api';
  }
})();

export default API_BASE_URL;
