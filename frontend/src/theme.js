import { createTheme } from '@mui/material/styles';

// A simple theme inspired by professional job portals (LinkedIn-like)
const theme = createTheme({
  palette: {
    primary: {
      main: '#0a66c2' // LinkedIn blue-ish
    },
    secondary: {
      main: '#00a67e'
    },
    background: {
      default: '#f4f6f8'
    }
  },
  typography: {
    fontFamily: [
      'Roboto',
      'Helvetica',
      'Arial',
      'sans-serif'
    ].join(',')
  }
});

export default theme;
