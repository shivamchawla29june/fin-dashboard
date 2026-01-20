import React, { useState } from "react";
import {
  Box,
  Grid,
  Card,
  CardContent,
  Typography,
  Button,
  Chip,
  IconButton,
  Tabs,
  Tab,
  Paper,
  Alert,
  CircularProgress,
} from "@mui/material";
import {
  AccountBalance,
  TrendingUp,
  TrendingDown,
  AttachMoney,
  Refresh,
  Add,
  Warning,
  CheckCircle,
} from "@mui/icons-material";
import {
  PieChart,
  Pie,
  Cell,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
} from "recharts";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { toast } from "react-hot-toast";

import { useApi } from "@/hooks/useApi";
import { BankConnectDialog } from "./BankConnectDialog";
import { TransactionList } from "./TransactionList";
import { BudgetOverview } from "./BudgetOverview";
import { SpendingInsights } from "./SpendingInsights";

interface DashboardStats {
  totalSpending: number;
  topCategories: Array<{
    category__name: string;
    category__color: string;
    total_amount: number;
  }>;
  recentTransactions: Array<any>;
  periodDays: number;
}

const COLORS = ["#0088FE", "#00C49F", "#FFBB28", "#FF8042", "#8884D8"];

export const FinancialDashboard: React.FC = () => {
  const [activeTab, setActiveTab] = useState(0);
  const [bankConnectOpen, setBankConnectOpen] = useState(false);
  const api = useApi();
  const queryClient = useQueryClient();

  // // Fetch dashboard data
  const { data: dashboardData, isLoading: dashboardLoading } =
    useQuery<DashboardStats>({
      queryKey: ["dashboard", "spending-summary"],
      queryFn: () => api.get("/v1/core/transactions/spending_summary/?days=30"),
    });

  console.log(dashboardData, dashboardLoading);

  // // Fetch accounts
  // const { data: accounts, isLoading: accountsLoading } = useQuery({
  //   queryKey: ["accounts"],
  //   queryFn: () => api.get("/v1/core/accounts/"),
  // });

  // // Fetch budgets
  // const { data: budgets, isLoading: budgetsLoading } = useQuery({
  //   queryKey: ["budgets", "status"],
  //   queryFn: () => api.get("/v1/core/budgets/budget_status/"),
  // });

  // // Fetch insights
  // const { data: insights, isLoading: insightsLoading } = useQuery({
  //   queryKey: ["insights"],
  //   queryFn: () => api.get("/v1/core/insights/"),
  // });

  // // Sync with Plaid mutation
  // const syncWithPlaid = useMutation({
  //   mutationFn: (accessToken: string) =>
  //     api.post("/v1/core/transactions/sync_with_plaid/", {
  //       access_token: accessToken,
  //     }),
  //   onSuccess: () => {
  //     toast.success("Transactions synced successfully!");
  //     queryClient.invalidateQueries({ queryKey: ["transactions"] });
  //     queryClient.invalidateQueries({ queryKey: ["dashboard"] });
  //   },
  //   onError: (error: any) => {
  //     toast.error(
  //       "Failed to sync transactions: " + (error.message || "Unknown error")
  //     );
  //   },
  // });

  // const handleTabChange = (event: React.SyntheticEvent, newValue: number) => {
  //   setActiveTab(newValue);
  // };

  // const handleBankConnect = (accessToken: string) => {
  //   syncWithPlaid.mutate(accessToken);
  //   setBankConnectOpen(false);
  // };

  // if (dashboardLoading || accountsLoading) {
  //   return (
  //     <Box
  //       display="flex"
  //       justifyContent="center"
  //       alignItems="center"
  //       minHeight="400px"
  //     >
  //       <CircularProgress />
  //     </Box>
  //   );
  // }

  // const totalSpending = dashboardData?.totalSpending || 0;
  // const topCategories = dashboardData?.topCategories || [];
  // const recentTransactions = dashboardData?.recentTransactions || [];

  return (
    // <Box sx={{ p: 3 }}>
    //   {/* Header */}
    //   <Box
    //     display="flex"
    //     justifyContent="space-between"
    //     alignItems="center"
    //     mb={3}
    //   >
    //     <Typography variant="h4" component="h1" fontWeight="bold">
    //       Financial Dashboard
    //     </Typography>
    //     <Box>
    //       <Button
    //         variant="outlined"
    //         startIcon={<Add />}
    //         onClick={() => setBankConnectOpen(true)}
    //         sx={{ mr: 2 }}
    //       >
    //         Connect Bank
    //       </Button>
    //       <Button
    //         variant="contained"
    //         startIcon={<Refresh />}
    //         onClick={() => queryClient.invalidateQueries()}
    //         disabled={syncWithPlaid.isPending}
    //       >
    //         Refresh
    //       </Button>
    //     </Box>
    //   </Box>

    //   {/* Quick Stats */}
    //   <Grid container spacing={3} mb={3}>
    //     <Grid item xs={12} sm={6} md={3}>
    //       <Card>
    //         <CardContent>
    //           <Box
    //             display="flex"
    //             alignItems="center"
    //             justifyContent="space-between"
    //           >
    //             <Box>
    //               <Typography color="textSecondary" gutterBottom>
    //                 Total Spending
    //               </Typography>
    //               <Typography variant="h4" component="div">
    //                 ${totalSpending.toFixed(2)}
    //               </Typography>
    //             </Box>
    //             <AttachMoney color="primary" sx={{ fontSize: 40 }} />
    //           </Box>
    //         </CardContent>
    //       </Card>
    //     </Grid>

    //     <Grid item xs={12} sm={6} md={3}>
    //       <Card>
    //         <CardContent>
    //           <Box
    //             display="flex"
    //             alignItems="center"
    //             justifyContent="space-between"
    //           >
    //             <Box>
    //               <Typography color="textSecondary" gutterBottom>
    //                 Accounts
    //               </Typography>
    //               <Typography variant="h4" component="div">
    //                 {accounts?.length || 0}
    //               </Typography>
    //             </Box>
    //             <AccountBalance color="success" sx={{ fontSize: 40 }} />
    //           </Box>
    //         </CardContent>
    //       </Card>
    //     </Grid>

    //     <Grid item xs={12} sm={6} md={3}>
    //       <Card>
    //         <CardContent>
    //           <Box
    //             display="flex"
    //             alignItems="center"
    //             justifyContent="space-between"
    //           >
    //             <Box>
    //               <Typography color="textSecondary" gutterBottom>
    //                 Active Budgets
    //               </Typography>
    //               <Typography variant="h4" component="div">
    //                 {budgets?.filter((b: any) => b.is_active).length || 0}
    //               </Typography>
    //             </Box>
    //             <TrendingUp color="info" sx={{ fontSize: 40 }} />
    //           </Box>
    //         </CardContent>
    //       </Card>
    //     </Grid>

    //     <Grid item xs={12} sm={6} md={3}>
    //       <Card>
    //         <CardContent>
    //           <Box
    //             display="flex"
    //             alignItems="center"
    //             justifyContent="space-between"
    //           >
    //             <Box>
    //               <Typography color="textSecondary" gutterBottom>
    //                 Insights
    //               </Typography>
    //               <Typography variant="h4" component="div">
    //                 {insights?.filter((i: any) => !i.is_read).length || 0}
    //               </Typography>
    //             </Box>
    //             <Warning color="warning" sx={{ fontSize: 40 }} />
    //           </Box>
    //         </CardContent>
    //       </Card>
    //     </Grid>
    //   </Grid>

    //   {/* Main Content Tabs */}
    //   <Paper sx={{ mb: 3 }}>
    //     <Tabs
    //       value={activeTab}
    //       onChange={handleTabChange}
    //       sx={{ borderBottom: 1, borderColor: "divider" }}
    //     >
    //       <Tab label="Overview" />
    //       <Tab label="Transactions" />
    //       <Tab label="Budgets" />
    //       <Tab label="Insights" />
    //     </Tabs>
    //   </Paper>

    //   {/* Tab Content */}
    //   {activeTab === 0 && (
    //     <Grid container spacing={3}>
    //       {/* Spending by Category Chart */}
    //       <Grid item xs={12} md={6}>
    //         <Card>
    //           <CardContent>
    //             <Typography variant="h6" gutterBottom>
    //               Spending by Category
    //             </Typography>
    //             <ResponsiveContainer width="100%" height={300}>
    //               <PieChart>
    //                 <Pie
    //                   data={topCategories}
    //                   cx="50%"
    //                   cy="50%"
    //                   labelLine={false}
    //                   label={({ category__name, total_amount }) =>
    //                     `${category__name}: $${total_amount.toFixed(2)}`
    //                   }
    //                   outerRadius={80}
    //                   fill="#8884d8"
    //                   dataKey="total_amount"
    //                 >
    //                   {topCategories.map((entry, index) => (
    //                     <Cell
    //                       key={`cell-${index}`}
    //                       fill={
    //                         entry.category__color ||
    //                         COLORS[index % COLORS.length]
    //                       }
    //                     />
    //                   ))}
    //                 </Pie>
    //                 <Tooltip formatter={(value) => [`$${value}`, "Amount"]} />
    //               </PieChart>
    //             </ResponsiveContainer>
    //           </CardContent>
    //         </Card>
    //       </Grid>

    //       {/* Recent Transactions */}
    //       <Grid item xs={12} md={6}>
    //         <Card>
    //           <CardContent>
    //             <Typography variant="h6" gutterBottom>
    //               Recent Transactions
    //             </Typography>
    //             <TransactionList
    //               transactions={recentTransactions.slice(0, 5)}
    //               compact
    //             />
    //           </CardContent>
    //         </Card>
    //       </Grid>
    //     </Grid>
    //   )}

    //   {activeTab === 1 && <TransactionList transactions={recentTransactions} />}

    //   {activeTab === 2 && <BudgetOverview budgets={budgets || []} />}

    //   {activeTab === 3 && <SpendingInsights insights={insights || []} />}

    //   {/* Bank Connect Dialog */}
    //   <BankConnectDialog
    //     open={bankConnectOpen}
    //     onClose={() => setBankConnectOpen(false)}
    //     onConnect={handleBankConnect}
    //   />
    // </Box>
    <p> Financial Dashboard </p>
  );
};
