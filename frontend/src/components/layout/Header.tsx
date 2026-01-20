import React from 'react';
import {
  AppBar,
  Toolbar,
  Typography,
  Box,
  Chip,
} from '@mui/material';
import { Info } from '@mui/icons-material';

const Header: React.FC = () => {
  return (
    <AppBar
      position="static"
      color="default"
      elevation={1}
      sx={{ borderBottom: 1, borderColor: 'divider' }}
    >
      <Toolbar>
        <Typography variant="h6" component="div" sx={{ flexGrow: 1 }}>
          Skeleton App Dashboard
        </Typography>

        <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
          <Chip
            icon={<Info />}
            label="Development"
            size="small"
            color="primary"
            variant="outlined"
          />
        </Box>
      </Toolbar>
    </AppBar>
  );
};

export default Header;