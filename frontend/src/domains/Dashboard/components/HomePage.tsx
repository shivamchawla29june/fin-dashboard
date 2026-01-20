import React from 'react';
import {
  Box,
  Typography,
  Grid,
  Card,
  CardContent,
  Button,
  Paper,
} from '@mui/material';
import {
  Dashboard,
  Settings,
  Info,
  Code,
} from '@mui/icons-material';
import { useNavigate } from 'react-router-dom';

const HomePage: React.FC = () => {
  const navigate = useNavigate();

  const quickActions = [
    {
      title: 'Dashboard',
      description: 'Explore the main dashboard interface',
      icon: <Dashboard />,
      action: () => navigate('/dashboard'),
      color: '#1976d2',
    },
    {
      title: 'Settings',
      description: 'Configure application preferences',
      icon: <Settings />,
      action: () => navigate('/settings'),
      color: '#9c27b0',
    },
    {
      title: 'API Info',
      description: 'View API documentation and health',
      icon: <Info />,
      action: () => window.open('/swagger/', '_blank'),
      color: '#2e7d32',
    },
  ];

  return (
    <Box>
      <Paper sx={{ p: 3, mb: 3, background: 'linear-gradient(135deg, #1976d2 0%, #42a5f5 100%)', color: 'white' }}>
        <Typography variant="h4" gutterBottom>
          Welcome to Skeleton App!
        </Typography>
        <Typography variant="h6" sx={{ opacity: 0.9 }}>
          A clean, minimal starting point for your next project
        </Typography>
      </Paper>

      <Grid container spacing={3}>
        {quickActions.map((action, index) => (
          <Grid item xs={12} md={4} key={index}>
            <Card
              sx={{
                height: '100%',
                cursor: 'pointer',
                transition: 'transform 0.2s',
                '&:hover': {
                  transform: 'translateY(-4px)',
                }
              }}
              onClick={action.action}
            >
              <CardContent sx={{ textAlign: 'center', p: 3 }}>
                <Box
                  sx={{
                    display: 'inline-flex',
                    alignItems: 'center',
                    justifyContent: 'center',
                    width: 64,
                    height: 64,
                    borderRadius: '50%',
                    backgroundColor: action.color,
                    color: 'white',
                    mb: 2,
                  }}
                >
                  {action.icon}
                </Box>
                <Typography variant="h6" gutterBottom>
                  {action.title}
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  {action.description}
                </Typography>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>

      <Paper sx={{ p: 3, mt: 3 }}>
        <Typography variant="h5" gutterBottom>
          Getting Started
        </Typography>
        <Grid container spacing={2}>
          <Grid item xs={12} md={6}>
            <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
              <Code sx={{ mr: 1, color: 'primary.main' }} />
              <Typography variant="body1">
                This skeleton includes React, Material-UI, and Django REST API
              </Typography>
            </Box>
            <Button variant="outlined" onClick={() => navigate('/dashboard')}>
              Explore Dashboard
            </Button>
          </Grid>
          <Grid item xs={12} md={6}>
            <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
              <Info sx={{ mr: 1, color: 'primary.main' }} />
              <Typography variant="body1">
                View API documentation and configure your app
              </Typography>
            </Box>
            <Button variant="outlined" onClick={() => window.open('/swagger/', '_blank')}>
              View API Docs
            </Button>
          </Grid>
        </Grid>
      </Paper>
    </Box>
  );
};

export default HomePage;