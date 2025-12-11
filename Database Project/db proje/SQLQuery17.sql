# Testing & Documentation

## 1. Testing

### Test Case 1: Add Expense
- **Description**: Test inserting a new expense via stored procedure.
- **Steps**:
  1. Execute `EXEC dbo.sp_AddExpense @CategoryID=1, @Amount=123.45, @Description='Test expense', @ExpenseDate='2025-05-20', @CreatedBy=1;`
  2. Verify the returned NewExpenseID.
  3. Check `SELECT * FROM dbo.Expense WHERE ExpenseID = <NewExpenseID>;`
- **Expected**: A row with matching values appears; Status = 0; CreatedAt populated.

### Test Case 2: Approve Expense by Unauthorized User
- **Description**: Attempt to approve high-value expense with a Resident account.
- **Steps**:
  1. Ensure there is an expense > 5000 (e.g. ExpenseID=2).
  2. Execute `EXEC dbo.sp_ApproveExpense @ExpenseID=2, @ApprovedBy=2;`
- **Expected**: Error “Only a Manager can approve expenses > 5000.”

### Test Case 3: Approve Expense by Manager
- **Description**: Approve the same expense with Manager account.
- **Steps**:
  1. Execute `EXEC dbo.sp_ApproveExpense @ExpenseID=2, @ApprovedBy=1;`
  2. Check `SELECT Status, ApprovedBy FROM dbo.Expense WHERE ExpenseID=2;`
- **Expected**: Status = 1; ApprovedBy = 1.

### Test Case 4: Add Payment
- **Description**: Insert a payment and verify.
- **Steps**:
  1. Execute `EXEC dbo.sp_AddPayment @UserID=2, @Amount=77.77, @Method='Test', @InvoiceNumber='INV-TEST';`
  2. Verify returned NewPaymentID and `SELECT * FROM dbo.Payment WHERE PaymentID=<NewPaymentID>;`
- **Expected**: A new row with correct values; Status = 1.

### Test Case 5: Get Financial Report
- **Description**: Summarize income and expenses over a period.
- **Steps**:
  1. Execute `EXEC dbo.sp_GetFinancialReport @StartDate='2025-05-01', @EndDate='2025-05-31';`
- **Expected**: TotalIncome and TotalExpenses numbers match sum of Payments and approved Expenses in period.

### Test Case 6: Trigger UpdatedAt
- **Description**: Update an existing record and verify UpdatedAt changes.
- **Steps**:
  1. `UPDATE dbo.Building SET Name = 'Central Plaza X' WHERE BuildingID = 1;`
  2. `SELECT CreatedAt, UpdatedAt FROM dbo.Building WHERE BuildingID = 1;`
- **Expected**: UpdatedAt > CreatedAt.

### Test Results
- Record actual outcomes here (e.g. “Test Case 1: Passed”, “Test Case 2: Failed – got error…”).

## 2. Documentation

### 2.1. Project Overview
A SQL Server database for apartment management, supporting user roles, dues collection, expense tracking, and reporting.

### 2.2. ER Diagram
*(Embed or reference the exported ER diagram image here, e.g.:)*
![ER Diagram](ER_Diagram.png)

### 2.3. Tables & Columns
- **Building** (BuildingID PK, Name, Address, CreatedAt, UpdatedAt)  
- **Apartment** (ApartmentID PK, BuildingID FK, UnitNumber, Floor, CreatedAt, UpdatedAt)  
- **Role**, **User**, **UserRole**, **ExpenseCategory**, **Expense**, **Payment**  
*(List each with brief column list.)*

### 2.4. Stored Procedures
- **sp_AddExpense** – Insert new expense  
- **sp_ApproveExpense** – Approve expense with role checks  
- **sp_AddPayment** – Insert new payment  
- **sp_GetFinancialReport** – Summarize income & expenses  
- **sp_GetUserPaymentHistory**, **sp_GetExpensesByCategory**, etc.

### 2.5. Usage Examples
```sql
EXEC dbo.sp_AddExpense ...;
EXEC dbo.sp_GetUserPaymentHistory @UserID=1;
