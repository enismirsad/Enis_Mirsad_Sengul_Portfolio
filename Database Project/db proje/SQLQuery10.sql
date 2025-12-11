USE ApartmentManagement;
GO

-- 1) ExpenseCategory
CREATE TABLE dbo.ExpenseCategory (
    CategoryID    INT           IDENTITY(1,1) PRIMARY KEY,
    Name          NVARCHAR(100) NOT NULL UNIQUE,
    Description   NVARCHAR(200) NULL,
    CreatedAt     DATETIME2     NOT NULL DEFAULT GETDATE(),
    UpdatedAt     DATETIME2     NOT NULL DEFAULT GETDATE()
);
GO

-- 2) Expense
CREATE TABLE dbo.Expense (
    ExpenseID     INT           IDENTITY(1,1) PRIMARY KEY,
    CategoryID    INT           NOT NULL,
    Amount        DECIMAL(18,2) NOT NULL,
    Description   NVARCHAR(200) NULL,
    ExpenseDate   DATE          NOT NULL,
    CreatedBy     INT           NOT NULL,
    ApprovedBy    INT           NULL,
    Status        TINYINT       NOT NULL DEFAULT 0,
    CreatedAt     DATETIME2     NOT NULL DEFAULT GETDATE(),
    UpdatedAt     DATETIME2     NOT NULL DEFAULT GETDATE(),
    CONSTRAINT FK_Expense_Category FOREIGN KEY (CategoryID)
        REFERENCES dbo.ExpenseCategory(CategoryID),
    CONSTRAINT FK_Expense_CreatedBy  FOREIGN KEY (CreatedBy)
        REFERENCES dbo.[User](UserID),
    CONSTRAINT FK_Expense_ApprovedBy FOREIGN KEY (ApprovedBy)
        REFERENCES dbo.[User](UserID)
);
GO

-- 3) Payment
CREATE TABLE dbo.Payment (
    PaymentID     INT           IDENTITY(1,1) PRIMARY KEY,
    UserID        INT           NOT NULL,
    Amount        DECIMAL(18,2) NOT NULL,
    PaymentDate   DATE          NOT NULL DEFAULT GETDATE(),
    Method        NVARCHAR(50)  NOT NULL,
    InvoiceNumber NVARCHAR(50)  NOT NULL UNIQUE,
    Status        TINYINT       NOT NULL DEFAULT 1,
    CreatedAt     DATETIME2     NOT NULL DEFAULT GETDATE(),
    UpdatedAt     DATETIME2     NOT NULL DEFAULT GETDATE(),
    CONSTRAINT FK_Payment_User FOREIGN KEY (UserID)
        REFERENCES dbo.[User](UserID)
);
GO
