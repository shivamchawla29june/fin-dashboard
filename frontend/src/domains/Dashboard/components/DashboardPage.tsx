import React from 'react';
import {
  Box,
  Typography,
  Grid,
  Card,
  CardContent,
  Paper,
} from '@mui/material';
import {
  TrendingUp,
  TrendingDown,
  Dashboard,
  People,
  Analytics,
  Storage,
} from '@mui/icons-material';

const DashboardPage: React.FC = () => {
  // Mock data - replace with real data from API
  const stats = [
    {
      title: 'Total Users',
      value: '1,234',
      change: '+2.5%',
      positive: true,
      icon: <People />,
    },
    {
      title: 'Active Sessions',
      value: '567',
      change: '+8.2%',
      positive: true,
      icon: <Dashboard />,
    },
    {
      title: 'Data Processing',
      value: '89%',
      change: '+12%',
      positive: true,
      icon: <Analytics />,
    },
    {
      title: 'Storage Used',
      value: '12.4 GB',
      change: '+15.3%',
      positive: true,
      icon: <Storage />,
    },
  ];

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Dashboard Overview
      </Typography>

      <Grid container spacing={3}>
        {stats.map((stat, index) => (
          <Grid item xs={12} sm={6} md={3} key={index}>
            <Card>
              <CardContent>
                <Box sx={{ display: 'flex', alignItems: 'center', mb: 1 }}>
                  <Box
                    sx={{
                      display: 'flex',
                      alignItems: 'center',
                      justifyContent: 'center',
                      width: 40,
                      height: 40,
                      borderRadius: '50%',
                      backgroundColor: stat.positive ? 'success.light' : 'error.light',
                      color: stat.positive ? 'success.dark' : 'error.dark',
                      mr: 2,
                    }}
                  >
                    {stat.icon}
                  </Box>
                  <Typography variant="h6" component="div">
                    {stat.value}
                  </Typography>
                </Box>
                <Typography variant="body2" color="text.secondary" gutterBottom>
                  {stat.title}
                </Typography>
                <Box sx={{ display: 'flex', alignItems: 'center' }}>
                  {stat.positive ? (
                    <TrendingUp sx={{ color: 'success.main', mr: 0.5, fontSize: 16 }} />
                  ) : (
                    <TrendingDown sx={{ color: 'error.main', mr: 0.5, fontSize: 16 }} />
                  )}
                  <Typography
                    variant="body2"
                    sx={{
                      color: stat.positive ? 'success.main' : 'error.main',
                      fontWeight: 500,
                    }}
                  >
                    {stat.change}
                  </Typography>
                </Box>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>

      <Grid container spacing={3} sx={{ mt: 2 }}>
        <Grid item xs={12} md={8}>
          <Paper sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom>
              Analytics Overview
            </Typography>
            <Box
              sx={{
                height: 300,
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                backgroundColor: 'grey.50',
                borderRadius: 1,
              }}
            >
              <Typography variant="body1" color="text.secondary">
                Chart Component (Recharts) - Coming Soon
              </Typography>
            </Box>
          </Paper>
        </Grid>
        <Grid item xs={12} md={4}>
          <Paper sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom>
              Recent Activities
            </Typography>
            <Box sx={{ display: 'flex', flexDirection: 'column', gap: 2 }}>
              {[1, 2, 3, 4, 5].map((activity) => (
                <Box
                  key={activity}
                  sx={{
                    display: 'flex',
                    justifyContent: 'space-between',
                    alignItems: 'center',
                    p: 1,
                    backgroundColor: 'grey.50',
                    borderRadius: 1,
                  }}
                >
                  <Box>
                    <Typography variant="body2" fontWeight={500}>
                      Activity {activity}
                    </Typography>
                    <Typography variant="caption" color="text.secondary">
                      Dec {activity}, 2024
                    </Typography>
                  </Box>
                  <Typography
                    variant="body2"
                    fontWeight={500}
                    sx={{
                      color: activity % 2 === 0 ? 'success.main' : 'info.main',
                    }}
                  >
                    {activity % 2 === 0 ? 'Completed' : 'Pending'}
                  </Typography>
                </Box>
              ))}
            </Box>
          </Paper>
        </Grid>
      </Grid>
    </Box>
  );
};

export default DashboardPage;