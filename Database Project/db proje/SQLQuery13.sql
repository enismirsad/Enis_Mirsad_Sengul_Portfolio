USE ApartmentManagement;
GO

-- 1) AddExpense Stored Procedure
CREATE PROCEDURE dbo.sp_AddExpense
    @CategoryID INT,
    @Amount DECIMAL(18,2),
    @Description NVARCHAR(200) = NULL,
    @ExpenseDate DATE,
    @CreatedBy INT
AS
BEGIN
    SET NOCOUNT ON;
    INSERT INTO dbo.Expense (CategoryID, Amount, Description, ExpenseDate, CreatedBy)
    VALUES (@CategoryID, @Amount, @Description, @ExpenseDate, @CreatedBy);
    SELECT SCOPE_IDENTITY() AS NewExpenseID;
END;
GO

-- 2) ApproveExpense Stored Procedure
CREATE PROCEDURE dbo.sp_ApproveExpense
    @ExpenseID INT,
    @ApprovedBy INT
AS
BEGIN
    SET NOCOUNT ON;

    DECLARE @Amount DECIMAL(18,2);
    SELECT @Amount = Amount FROM dbo.Expense WHERE ExpenseID = @ExpenseID;

    IF @Amount IS NULL
    BEGIN
        RAISERROR('Expense not found.',16,1);
        RETURN;
    END

    DECLARE @HasManagerRole BIT, @HasAssistantRole BIT;
    SELECT @HasManagerRole = 1
      FROM dbo.UserRole ur JOIN dbo.Role r ON ur.RoleID = r.RoleID
      WHERE ur.UserID = @ApprovedBy AND r.Name = 'Manager';

    SELECT @HasAssistantRole = 1
      FROM dbo.UserRole ur JOIN dbo.Role r ON ur.RoleID = r.RoleID
      WHERE ur.UserID = @ApprovedBy AND r.Name = 'Assistant Manager';

    IF @Amount > 5000
    BEGIN
        IF @HasManagerRole IS NULL
        BEGIN RAISERROR('Only a Manager can approve expenses > 5000.',16,1); RETURN; END
    END
    ELSE IF @Amount BETWEEN 1000 AND 5000
    BEGIN
        IF @HasAssistantRole IS NULL AND @HasManagerRole IS NULL
        BEGIN RAISERROR('Only Assistant Manager or Manager can approve expenses between 1000 and 5000.',16,1); RETURN; END
    END

    UPDATE dbo.Expense
      SET ApprovedBy = @ApprovedBy, Status = 1
    WHERE ExpenseID = @ExpenseID;

    SELECT 'Expense approved.' AS Message;
END;
GO

-- 3) AddPayment Stored Procedure
CREATE PROCEDURE dbo.sp_AddPayment
    @UserID INT,
    @Amount DECIMAL(18,2),
    @Method NVARCHAR(50),
    @InvoiceNumber NVARCHAR(50)
AS
BEGIN
    SET NOCOUNT ON;
    INSERT INTO dbo.Payment (UserID, Amount, Method, InvoiceNumber)
    VALUES (@UserID, @Amount, @Method, @InvoiceNumber);
    SELECT SCOPE_IDENTITY() AS NewPaymentID;
END;
GO

-- 4) GetFinancialReport Stored Procedure
CREATE PROCEDURE dbo.sp_GetFinancialReport
    @StartDate DATE,
    @EndDate DATE
AS
BEGIN
    SET NOCOUNT ON;
    SELECT
      (SELECT SUM(Amount) FROM dbo.Payment WHERE PaymentDate BETWEEN @StartDate AND @EndDate) AS TotalIncome,
      (SELECT SUM(Amount) FROM dbo.Expense WHERE ExpenseDate BETWEEN @StartDate AND @EndDate AND Status = 1) AS TotalExpenses;
END;
GO

-- 5) Triggers to auto-update UpdatedAt

-- Building
CREATE TRIGGER TR_Building_UpdateTimestamp
ON dbo.Building
AFTER UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    UPDATE b
      SET UpdatedAt = GETDATE()
    FROM dbo.Building b
    JOIN inserted i ON b.BuildingID = i.BuildingID;
END;
GO

-- Apartment
CREATE TRIGGER TR_Apartment_UpdateTimestamp
ON dbo.Apartment
AFTER UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    UPDATE a
      SET UpdatedAt = GETDATE()
    FROM dbo.Apartment a
    JOIN inserted i ON a.ApartmentID = i.ApartmentID;
END;
GO

-- [User]
CREATE TRIGGER TR_User_UpdateTimestamp
ON dbo.[User]
AFTER UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    UPDATE u
      SET UpdatedAt = GETDATE()
    FROM dbo.[User] u
    JOIN inserted i ON u.UserID = i.UserID;
END;
GO

-- Role
CREATE TRIGGER TR_Role_UpdateTimestamp
ON dbo.Role
AFTER UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    UPDATE r
      SET UpdatedAt = GETDATE()
    FROM dbo.Role r
    JOIN inserted i ON r.RoleID = i.RoleID;
END;
GO

-- UserRole (updates AssignedAt)
CREATE TRIGGER TR_UserRole_UpdateTimestamp
ON dbo.UserRole
AFTER UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    UPDATE ur
      SET AssignedAt = GETDATE()
    FROM dbo.UserRole ur
    JOIN inserted i ON ur.UserRoleID = i.UserRoleID;
END;
GO

-- ExpenseCategory
CREATE TRIGGER TR_ExpenseCategory_UpdateTimestamp
ON dbo.ExpenseCategory
AFTER UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    UPDATE ec
      SET UpdatedAt = GETDATE()
    FROM dbo.ExpenseCategory ec
    JOIN inserted i ON ec.CategoryID = i.CategoryID;
END;
GO

-- Expense
CREATE TRIGGER TR_Expense_UpdateTimestamp
ON dbo.Expense
AFTER UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    UPDATE e
      SET UpdatedAt = GETDATE()
    FROM dbo.Expense e
    JOIN inserted i ON e.ExpenseID = i.ExpenseID;
END;
GO

-- Payment
CREATE TRIGGER TR_Payment_UpdateTimestamp
ON dbo.Payment
AFTER UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    UPDATE p
      SET UpdatedAt = GETDATE()
    FROM dbo.Payment p
    JOIN inserted i ON p.PaymentID = i.PaymentID;
END;
GO
