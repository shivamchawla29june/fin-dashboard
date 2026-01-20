import React from "react";
import {
  Box,
  List,
  ListItem,
  ListItemText,
  ListItemSecondaryAction,
  Chip,
  Typography,
  IconButton,
  Paper,
  Divider,
  Avatar,
} from "@mui/material";
import { TrendingUp, TrendingDown, Receipt } from "@mui/icons-material";
import { format } from "date-fns";

interface Transaction {
  id: string;
  description: string;
  amount: number;
  transaction_type: "debit" | "credit";
  category_name?: string;
  category_color?: string;
  merchant?: string;
  transaction_date: string;
  account_name?: string;
}

interface TransactionListProps {
  transactions: Transaction[];
  compact?: boolean;
}

export const TransactionList: React.FC<TransactionListProps> = ({
  transactions,
  compact = false,
}) => {
  const formatAmount = (amount: number, type: string) => {
    const formatted = `$${Math.abs(amount).toFixed(2)}`;
    return type === "debit" ? `-${formatted}` : `+${formatted}`;
  };

  const getTransactionIcon = (type: string) => {
    return type === "debit" ? <TrendingDown /> : <TrendingUp />;
  };

  const getTransactionColor = (type: string) => {
    return type === "debit" ? "error" : "success";
  };

  if (transactions.length === 0) {
    return (
      <Box textAlign="center" py={4}>
        <Receipt sx={{ fontSize: 48, color: "text.secondary", mb: 2 }} />
        <Typography variant="h6" color="text.secondary">
          No transactions found
        </Typography>
        <Typography variant="body2" color="text.secondary">
          Connect your bank account to see your transactions
        </Typography>
      </Box>
    );
  }

  return (
    <Paper>
      <List disablePadding>
        {transactions.map((transaction, index) => (
          <React.Fragment key={transaction.id}>
            <ListItem
              sx={{
                py: compact ? 1 : 2,
                px: 2,
              }}
            >
              <Avatar
                sx={{
                  bgcolor: transaction.category_color || "primary.main",
                  mr: 2,
                  width: compact ? 32 : 40,
                  height: compact ? 32 : 40,
                }}
              >
                {getTransactionIcon(transaction.transaction_type)}
              </Avatar>

              <ListItemText
                primary={
                  <Box display="flex" alignItems="center" gap={1}>
                    <Typography variant={compact ? "body2" : "body1"} noWrap>
                      {transaction.description}
                    </Typography>
                    {transaction.merchant && (
                      <Typography variant="caption" color="text.secondary">
                        at {transaction.merchant}
                      </Typography>
                    )}
                  </Box>
                }
                secondary={
                  <Box display="flex" alignItems="center" gap={1} mt={0.5}>
                    <Typography variant="caption" color="text.secondary">
                      {format(
                        new Date(transaction.transaction_date),
                        "MMM dd, yyyy"
                      )}
                    </Typography>
                    {transaction.category_name && (
                      <Chip
                        label={transaction.category_name}
                        size="small"
                        sx={{
                          bgcolor: transaction.category_color || "primary.main",
                          color: "white",
                          fontSize: "0.7rem",
                          height: 20,
                        }}
                      />
                    )}
                    {transaction.account_name && (
                      <Typography variant="caption" color="text.secondary">
                        • {transaction.account_name}
                      </Typography>
                    )}
                  </Box>
                }
              />

              <ListItemSecondaryAction>
                <Typography
                  variant={compact ? "body2" : "h6"}
                  color={`${getTransactionColor(
                    transaction.transaction_type
                  )}.main`}
                  fontWeight="bold"
                >
                  {formatAmount(
                    transaction.amount,
                    transaction.transaction_type
                  )}
                </Typography>
              </ListItemSecondaryAction>
            </ListItem>
            {index < transactions.length - 1 && <Divider />}
          </React.Fragment>
        ))}
      </List>
    </Paper>
  );
};
