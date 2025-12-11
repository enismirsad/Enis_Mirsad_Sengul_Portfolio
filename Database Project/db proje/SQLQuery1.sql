# Project Requirements

## 1. Functional Requirements

1. **User Management**
   - Register users with profile details (name, contact info, apartment number, etc.)
   - Assign one or more roles (Manager, Assistant Manager, Controller, Resident)
   - Role-based authorization (e.g., only Managers can approve high-value expenses)
   - Track user status (active/inactive) and maintain history

2. **Dues Collection**
   - Record monthly maintenance fees as income
   - Support fixed and recurring fee schedules
   - Track payment history with timestamps
   - Record payment status (paid, pending, overdue)
   - Calculate balance per resident

3. **Expense Tracking**
   - Record recurring expenses (utilities, cleaning, maintenance, staff salaries)
   - Record one-time expenses (repairs, upgrades, equipment purchases)
   - Approval workflows based on amount thresholds
   - Categorize expenses by budget category and responsible user
   - Store invoice/receipt references

4. **Financial Reporting**
   - Double-entry approach: incomes increase balance, expenses decrease it
   - Reports:
     - Total income and expenses for a given period
     - Current site balance
     - Payment status report per resident
     - Budget variance analysis
     - Expense category breakdown

5. **Optional/Advanced Features**
   - Maintenance request tracking and scheduling
   - Building asset and inventory management
   - Meeting minutes and decision logs
   - Document storage for important files
   - Payment reminders and announcement notifications
