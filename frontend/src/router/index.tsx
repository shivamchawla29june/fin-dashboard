import React from "react";
import { createBrowserRouter, Navigate } from "react-router-dom";
import { ROUTES } from "@/utils/constants";

// Layouts
import AppLayout from "@/components/layout/AppLayout";

// App pages
import HomePage from "@/domains/Dashboard/components/HomePage";
import DashboardPage from "@/domains/Dashboard/components/DashboardPage";
import { FinancialDashboard } from "@/domains/Financial/components/FinancialDashboard";

export const router = createBrowserRouter([
  {
    path: "/",
    element: <AppLayout />,
    children: [
      {
        index: true,
        element: <HomePage />,
      },
      {
        path: ROUTES.DASHBOARD,
        element: <DashboardPage />,
      },
      {
        path: "/financial",
        element: <FinancialDashboard />,
      },
      {
        path: ROUTES.SETTINGS,
        element: <div>Settings Page (Coming Soon)</div>,
      },
    ],
  },
  // Catch all route
  {
    path: "*",
    element: <Navigate to={ROUTES.HOME} replace />,
  },
]);
