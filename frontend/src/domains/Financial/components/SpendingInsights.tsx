import React from "react";
import {
  Box,
  Card,
  CardContent,
  Typography,
  Chip,
  IconButton,
  Grid,
  Button,
  Alert,
  Divider,
} from "@mui/material";
import {
  TrendingUp,
  TrendingDown,
  Warning,
  Lightbulb,
  CheckCircle,
  Refresh,
} from "@mui/icons-material";

interface Insight {
  id: string;
  insight_type: string;
  title: string;
  description: string;
  category_name?: string;
  category_color?: string;
  amount?: number;
  priority: number;
  is_read: boolean;
  created_at: string;
}

interface SpendingInsightsProps {
  insights: Insight[];
}

export const SpendingInsights: React.FC<SpendingInsightsProps> = ({
  insights,
}) => {
  const getInsightIcon = (type: string) => {
    switch (type) {
      case "spending_trend":
        return <TrendingUp />;
      case "unusual_spending":
        return <Warning />;
      case "budget_alert":
        return <Warning />;
      case "savings_opportunity":
        return <Lightbulb />;
      case "category_analysis":
        return <TrendingDown />;
      default:
        return <Lightbulb />;
    }
  };

  const getInsightColor = (type: string, priority: number) => {
    if (priority === 3) return "error";
    if (priority === 2) return "warning";
    return "info";
  };

  const getPriorityText = (priority: number) => {
    switch (priority) {
      case 3:
        return "High";
      case 2:
        return "Medium";
      case 1:
        return "Low";
      default:
        return "Low";
    }
  };

  const unreadInsights = insights.filter((insight) => !insight.is_read);
  const readInsights = insights.filter((insight) => insight.is_read);

  if (insights.length === 0) {
    return (
      <Box textAlign="center" py={4}>
        <Typography variant="h6" color="text.secondary" gutterBottom>
          No insights available
        </Typography>
        <Typography variant="body2" color="text.secondary" paragraph>
          We'll analyze your spending patterns and provide personalized
          insights.
        </Typography>
        <Button variant="contained" startIcon={<Refresh />}>
          Generate Insights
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
          Spending Insights
        </Typography>
        <Box>
          <Button variant="outlined" startIcon={<Refresh />} sx={{ mr: 1 }}>
            Refresh
          </Button>
          <Button variant="contained" startIcon={<Refresh />}>
            Generate New
          </Button>
        </Box>
      </Box>

      {unreadInsights.length > 0 && (
        <Box mb={3}>
          <Typography variant="h6" gutterBottom color="primary">
            New Insights ({unreadInsights.length})
          </Typography>
          <Grid container spacing={2}>
            {unreadInsights.map((insight) => (
              <Grid item xs={12} key={insight.id}>
                <Card sx={{ border: "2px solid", borderColor: "primary.main" }}>
                  <CardContent>
                    <Box display="flex" alignItems="center" mb={2}>
                      <Box
                        sx={{
                          bgcolor: `${getInsightColor(
                            insight.insight_type,
                            insight.priority
                          )}.main`,
                          color: "white",
                          borderRadius: "50%",
                          p: 1,
                          mr: 2,
                        }}
                      >
                        {getInsightIcon(insight.insight_type)}
                      </Box>
                      <Box flexGrow={1}>
                        <Typography variant="h6" component="div">
                          {insight.title}
                        </Typography>
                        <Box
                          display="flex"
                          alignItems="center"
                          gap={1}
                          mt={0.5}
                        >
                          <Chip
                            label={getPriorityText(insight.priority)}
                            size="small"
                            color={
                              getInsightColor(
                                insight.insight_type,
                                insight.priority
                              ) as any
                            }
                          />
                          {insight.category_name && (
                            <Chip
                              label={insight.category_name}
                              size="small"
                              sx={{
                                bgcolor:
                                  insight.category_color || "primary.main",
                                color: "white",
                              }}
                            />
                          )}
                        </Box>
                      </Box>
                      <IconButton size="small">
                        <CheckCircle />
                      </IconButton>
                    </Box>
                    <Typography
                      variant="body2"
                      color="text.secondary"
                      paragraph
                    >
                      {insight.description}
                    </Typography>
                    {insight.amount && (
                      <Typography variant="h6" color="primary">
                        ${insight.amount.toFixed(2)}
                      </Typography>
                    )}
                  </CardContent>
                </Card>
              </Grid>
            ))}
          </Grid>
        </Box>
      )}

      {readInsights.length > 0 && (
        <Box>
          <Typography variant="h6" gutterBottom>
            Previous Insights
          </Typography>
          <Grid container spacing={2}>
            {readInsights.map((insight) => (
              <Grid item xs={12} md={6} key={insight.id}>
                <Card>
                  <CardContent>
                    <Box display="flex" alignItems="center" mb={2}>
                      <Box
                        sx={{
                          bgcolor: "grey.300",
                          color: "grey.600",
                          borderRadius: "50%",
                          p: 1,
                          mr: 2,
                        }}
                      >
                        {getInsightIcon(insight.insight_type)}
                      </Box>
                      <Box flexGrow={1}>
                        <Typography variant="subtitle1" component="div">
                          {insight.title}
                        </Typography>
                        <Box
                          display="flex"
                          alignItems="center"
                          gap={1}
                          mt={0.5}
                        >
                          <Chip
                            label={getPriorityText(insight.priority)}
                            size="small"
                            variant="outlined"
                          />
                          {insight.category_name && (
                            <Chip
                              label={insight.category_name}
                              size="small"
                              variant="outlined"
                            />
                          )}
                        </Box>
                      </Box>
                    </Box>
                    <Typography variant="body2" color="text.secondary">
                      {insight.description}
                    </Typography>
                    {insight.amount && (
                      <Typography
                        variant="subtitle2"
                        color="text.secondary"
                        mt={1}
                      >
                        ${insight.amount.toFixed(2)}
                      </Typography>
                    )}
                  </CardContent>
                </Card>
              </Grid>
            ))}
          </Grid>
        </Box>
      )}
    </Box>
  );
};
