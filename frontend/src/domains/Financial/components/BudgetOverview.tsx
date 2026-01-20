import React from "react";
import {
  Box,
  Card,
  CardContent,
  Typography,
  LinearProgress,
  Chip,
  Grid,
  Button,
  Alert,
  IconButton,
} from "@mui/material";
import {
  Add,
  Warning,
  CheckCircle,
  TrendingUp,
  TrendingDown,
} from "@mui/icons-material";

interface Budget {
  budget_id: string;
  category_name: string;
  budget_amount: number;
  spent_amount: number;
  remaining_amount: number;
  percentage_used: number;
  alert_threshold: number;
  is_over_budget: boolean;
  is_near_limit: boolean;
}

interface BudgetOverviewProps {
  budgets: Budget[];
}

export const BudgetOverview: React.FC<BudgetOverviewProps> = ({ budgets }) => {
  const getBudgetStatus = (budget: Budget) => {
    if (budget.is_over_budget) {
      return { color: "error", icon: <TrendingUp />, text: "Over Budget" };
    } else if (budget.is_near_limit) {
      return { color: "warning", icon: <Warning />, text: "Near Limit" };
    } else {
      return { color: "success", icon: <CheckCircle />, text: "On Track" };
    }
  };

  const getProgressColor = (budget: Budget) => {
    if (budget.is_over_budget) return "error";
    if (budget.is_near_limit) return "warning";
    return "primary";
  };

  if (budgets.length === 0) {
    return (
      <Box textAlign="center" py={4}>
        <Typography variant="h6" color="text.secondary" gutterBottom>
          No budgets set up
        </Typography>
        <Typography variant="body2" color="text.secondary" paragraph>
          Create budgets to track your spending and stay on top of your
          finances.
        </Typography>
        <Button variant="contained" startIcon={<Add />}>
          Create Budget
        </Button>
      </Box>
    );
  }

  return (
    <Box>
      <Box
        display="flex"
        justifyContent="space-between"
        alignItems="center"
        mb={3}
      >
        <Typography variant="h5" component="h2">
          Budget Overview
        </Typography>
        <Button variant="outlined" startIcon={<Add />}>
          Add Budget
        </Button>
      </Box>

      <Grid container spacing={3}>
        {budgets.map((budget) => {
          const status = getBudgetStatus(budget);
          const progressColor = getProgressColor(budget);

          return (
            <Grid item xs={12} md={6} key={budget.budget_id}>
              <Card>
                <CardContent>
                  <Box
                    display="flex"
                    justifyContent="space-between"
                    alignItems="center"
                    mb={2}
                  >
                    <Typography variant="h6" component="div">
                      {budget.category_name}
                    </Typography>
                    <Chip
                      icon={status.icon}
                      label={status.text}
                      color={status.color as any}
                      size="small"
                    />
                  </Box>

                  <Box mb={2}>
                    <Box display="flex" justifyContent="space-between" mb={1}>
                      <Typography variant="body2" color="text.secondary">
                        Spent: ${budget.spent_amount.toFixed(2)}
                      </Typography>
                      <Typography variant="body2" color="text.secondary">
                        Budget: ${budget.budget_amount.toFixed(2)}
                      </Typography>
                    </Box>
                    <LinearProgress
                      variant="determinate"
                      value={Math.min(budget.percentage_used, 100)}
                      color={progressColor}
                      sx={{ height: 8, borderRadius: 4 }}
                    />
                    <Box display="flex" justifyContent="space-between" mt={1}>
                      <Typography variant="caption" color="text.secondary">
                        {budget.percentage_used.toFixed(1)}% used
                      </Typography>
                      <Typography variant="caption" color="text.secondary">
                        ${budget.remaining_amount.toFixed(2)} remaining
                      </Typography>
                    </Box>
                  </Box>

                  {budget.is_over_budget && (
                    <Alert severity="error" sx={{ mt: 2 }}>
                      You've exceeded your budget by $
                      {Math.abs(budget.remaining_amount).toFixed(2)}
                    </Alert>
                  )}

                  {budget.is_near_limit && !budget.is_over_budget && (
                    <Alert severity="warning" sx={{ mt: 2 }}>
                      You're approaching your budget limit. Consider reducing
                      spending.
                    </Alert>
                  )}
                </CardContent>
              </Card>
            </Grid>
          );
        })}
      </Grid>
    </Box>
  );
};
