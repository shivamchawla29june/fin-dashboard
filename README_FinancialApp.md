# Financial App - Bank Integration & Spending Analysis

A comprehensive financial application that connects with banks, categorizes spending, and provides intelligent insights about your financial habits.

## Features

### 🏦 Bank Integration

- **Plaid Integration**: Connect with 11,000+ financial institutions
- **Real-time Sync**: Automatically import transactions and account balances
- **Secure**: Bank-level security with encrypted data storage

### 📊 Spending Analysis

- **Smart Categorization**: AI-powered transaction categorization
- **Spending Trends**: Visual charts and analytics
- **Budget Tracking**: Set and monitor spending limits
- **Insights**: Personalized recommendations and alerts

### 💡 Key Components

#### Backend (Django)

- **Models**: Account, Transaction, Category, Budget, SpendingInsight
- **API**: RESTful endpoints for all financial data
- **Services**: Plaid integration and spending analysis
- **Security**: Encrypted financial data storage

#### Frontend (React + TypeScript)

- **Dashboard**: Overview with charts and quick stats
- **Transaction Management**: View, filter, and categorize transactions
- **Budget Tracking**: Create and monitor budgets
- **Insights**: AI-generated spending recommendations

## Quick Start

### Prerequisites

- Python 3.11+
- Node.js 18+
- PostgreSQL
- Redis
- Plaid account (for bank integration)

### Backend Setup

1. **Install Dependencies**

   ```bash
   cd backend
   pipenv install
   pipenv shell
   ```

2. **Environment Configuration**
   Create a `.env` file in the backend directory:

   ```env
   DEBUG=True
   DJANGO_ENVIRONMENT=local
   SECRET_KEY=your-secret-key-here
   DB_NAME=financial_app
   DB_USER=postgres
   DB_PASSWORD=your-password
   DB_HOST=localhost
   DB_PORT=5432
   REDIS_URL=redis://localhost:6379/1
   PLAID_CLIENT_ID=your-plaid-client-id
   PLAID_SECRET=your-plaid-secret
   ```

3. **Database Setup**

   ```bash
   python manage.py makemigrations
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py create_default_categories
   ```

4. **Run Development Server**
   ```bash
   python manage.py runserver
   ```

### Frontend Setup

1. **Install Dependencies**

   ```bash
   cd frontend
   npm install
   ```

2. **Run Development Server**

   ```bash
   npm run dev
   ```

3. **Access the Application**
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:8000
   - Admin Panel: http://localhost:8000/admin

## API Endpoints

### Authentication

- `POST /api/v1/auth/login/` - User login
- `POST /api/v1/auth/register/` - User registration

### Accounts

- `GET /api/v1/accounts/` - List user accounts
- `POST /api/v1/accounts/sync_with_plaid/` - Sync with Plaid

### Transactions

- `GET /api/v1/transactions/` - List transactions
- `POST /api/v1/transactions/sync_with_plaid/` - Sync transactions
- `GET /api/v1/transactions/spending_summary/` - Spending summary

### Categories

- `GET /api/v1/categories/` - List categories
- `GET /api/v1/categories/spending_by_category/` - Spending by category

### Budgets

- `GET /api/v1/budgets/` - List budgets
- `POST /api/v1/budgets/` - Create budget
- `GET /api/v1/budgets/budget_status/` - Budget status

### Insights

- `GET /api/v1/insights/` - List insights
- `POST /api/v1/insights/generate_insights/` - Generate new insights

## Plaid Integration

### Getting Started with Plaid

1. **Create Plaid Account**

   - Sign up at [Plaid Dashboard](https://dashboard.plaid.com/)
   - Create a new application
   - Get your Client ID and Secret

2. **Environment Setup**

   - Add your Plaid credentials to `.env`
   - Use sandbox environment for testing

3. **Testing**
   - Use Plaid's test credentials for sandbox testing
   - Test with various bank scenarios

### Supported Banks

- Major US banks (Chase, Bank of America, Wells Fargo, etc.)
- Credit unions
- Investment accounts
- Credit cards

## Data Models

### Account

- Bank account information
- Balance tracking
- Plaid integration data

### Transaction

- Financial transactions
- Categorization
- Merchant information
- Analysis metadata

### Category

- Spending categories
- Hierarchical structure
- Custom colors and icons

### Budget

- Spending limits
- Alert thresholds
- Period tracking

### SpendingInsight

- AI-generated insights
- Spending recommendations
- Trend analysis

## Security Features

- **Data Encryption**: All financial data encrypted at rest
- **Secure API**: JWT authentication and authorization
- **Plaid Security**: Bank-level security for account access
- **Audit Logging**: Complete transaction history

## Development

### Code Structure

```
backend/
├── core/
│   ├── models.py          # Financial data models
│   ├── views.py           # API endpoints
│   ├── serializers.py     # Data serialization
│   └── services/
│       └── bank_integration.py  # Plaid integration
├── config/
│   └── settings.py        # Django configuration
└── manage.py

frontend/
├── src/
│   ├── domains/
│   │   └── Financial/
│   │       └── components/  # React components
│   ├── hooks/
│   │   └── useApi.ts       # API integration
│   └── services/
│       └── api.ts          # API client
└── package.json
```

### Adding New Features

1. **Backend**: Add models, views, and serializers
2. **Frontend**: Create React components
3. **Integration**: Update API calls and state management

## Deployment

### Production Checklist

- [ ] Set up production database
- [ ] Configure Redis
- [ ] Set up Plaid production credentials
- [ ] Enable HTTPS
- [ ] Configure logging
- [ ] Set up monitoring

### Docker Support

```bash
# Build and run with Docker Compose
docker-compose up --build
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For questions or issues:

- Create an issue on GitHub
- Check the documentation
- Review the API documentation at `/swagger/`

## Roadmap

- [ ] Mobile app support
- [ ] Advanced ML categorization
- [ ] Investment tracking
- [ ] Bill reminders
- [ ] Financial goals
- [ ] Multi-currency support
- [ ] Tax reporting
- [ ] Family account sharing
