import React, { useState } from "react";
import {
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  Button,
  TextField,
  Box,
  Typography,
  Alert,
  CircularProgress,
} from "@mui/material";
import { useQuery, useMutation } from "@tanstack/react-query";
import { toast } from "react-hot-toast";

import { useApi } from "@/hooks/useApi";

interface BankConnectDialogProps {
  open: boolean;
  onClose: () => void;
  onConnect: (accessToken: string) => void;
}

export const BankConnectDialog: React.FC<BankConnectDialogProps> = ({
  open,
  onClose,
  onConnect,
}) => {
  const [accessToken, setAccessToken] = useState("");
  const api = useApi();

  // Create link token
  const { data: linkToken, isLoading: linkTokenLoading } = useQuery({
    queryKey: ["plaid", "link-token"],
    queryFn: () => api.post("/v1/core/accounts/create_link_token/"),
    enabled: open,
  });

  // Exchange public token
  const exchangeToken = useMutation({
    mutationFn: (publicToken: string) =>
      api.post("/v1/core/accounts/exchange_public_token/", {
        public_token: publicToken,
      }),
    onSuccess: (data) => {
      onConnect(data.access_token);
    },
    onError: (error: any) => {
      toast.error(
        "Failed to connect bank: " + (error.message || "Unknown error")
      );
    },
  });

  const handleConnect = () => {
    if (accessToken.trim()) {
      onConnect(accessToken.trim());
    } else {
      toast.error("Please enter a valid access token");
    }
  };

  const handlePlaidConnect = () => {
    if (linkToken) {
      // In a real app, you would use Plaid Link here
      // For now, we'll show a message about using the sandbox
      toast.info(
        "Plaid Link integration would open here. Use sandbox credentials for testing."
      );
    }
  };

  return (
    <Dialog open={open} onClose={onClose} maxWidth="sm" fullWidth>
      <DialogTitle>Connect Your Bank Account</DialogTitle>
      <DialogContent>
        <Box sx={{ pt: 2 }}>
          <Typography variant="body1" gutterBottom>
            Connect your bank account to automatically import transactions and
            track your spending.
          </Typography>

          <Alert severity="info" sx={{ mt: 2, mb: 3 }}>
            For testing purposes, you can use Plaid's sandbox environment. Use
            any credentials to test the integration.
          </Alert>

          <Box sx={{ mb: 3 }}>
            <Button
              variant="contained"
              fullWidth
              onClick={handlePlaidConnect}
              disabled={linkTokenLoading}
              startIcon={
                linkTokenLoading ? <CircularProgress size={20} /> : undefined
              }
            >
              {linkTokenLoading ? "Creating Link..." : "Connect with Plaid"}
            </Button>
          </Box>

          <Typography variant="body2" color="textSecondary" sx={{ mb: 2 }}>
            Or manually enter an access token:
          </Typography>

          <TextField
            fullWidth
            label="Access Token"
            value={accessToken}
            onChange={(e) => setAccessToken(e.target.value)}
            placeholder="Enter your Plaid access token"
            multiline
            rows={3}
            helperText="Get this from Plaid's sandbox or production environment"
          />
        </Box>
      </DialogContent>
      <DialogActions>
        <Button onClick={onClose}>Cancel</Button>
        <Button
          onClick={handleConnect}
          variant="contained"
          disabled={!accessToken.trim() || exchangeToken.isPending}
        >
          {exchangeToken.isPending ? "Connecting..." : "Connect"}
        </Button>
      </DialogActions>
    </Dialog>
  );
};
