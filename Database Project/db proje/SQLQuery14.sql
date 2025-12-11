USE ApartmentManagement;
GO

-- 1) Get payment history for a given user
CREATE PROCEDURE dbo.sp_GetUserPaymentHistory
    @UserID INT
AS
BEGIN
    SET NOCOUNT ON;
    SELECT
      p.PaymentID,
      p.Amount,
      p.PaymentDate,
      p.Method,
      p.InvoiceNumber,
      CASE p.Status WHEN 0 THEN 'Pending' WHEN 1 THEN 'Completed' END AS Status
    FROM dbo.Payment AS p
    WHERE p.UserID = @UserID
    ORDER BY p.PaymentDate DESC;
END;
GO

-- 2) Get all expenses in a given category
CREATE PROCEDURE dbo.sp_GetExpensesByCategory
    @CategoryID INT
AS
BEGIN
    SET NOCOUNT ON;
    SELECT
      e.ExpenseID,
      c.Name       AS CategoryName,
      e.Amount,
      e.ExpenseDate,
      u1.FirstName + ' ' + u1.LastName AS CreatedBy,
      ISNULL(u2.FirstName + ' ' + u2.LastName, '') AS ApprovedBy,
      CASE e.Status WHEN 0 THEN 'Pending' WHEN 1 THEN 'Approved' WHEN 2 THEN 'Rejected' END AS Status
    FROM dbo.Expense AS e
    JOIN dbo.ExpenseCategory AS c ON e.CategoryID = c.CategoryID
    JOIN dbo.[User]        AS u1 ON e.CreatedBy  = u1.UserID
    LEFT JOIN dbo.[User]   AS u2 ON e.ApprovedBy = u2.UserID
    WHERE e.CategoryID = @CategoryID
    ORDER BY e.ExpenseDate DESC;
END;
GO

-- 3) Get all expenses between two dates
CREATE PROCEDURE dbo.sp_GetExpensesBetweenDates
    @StartDate DATE,
    @EndDate   DATE
AS
BEGIN
    SET NOCOUNT ON;
    SELECT
      e.ExpenseID,
      c.Name       AS CategoryName,
      e.Amount,
      e.ExpenseDate,
      u1.FirstName + ' ' + u1.LastName AS CreatedBy,
      ISNULL(u2.FirstName + ' ' + u2.LastName, '') AS ApprovedBy,
      CASE e.Status WHEN 0 THEN 'Pending' WHEN 1 THEN 'Approved' WHEN 2 THEN 'Rejected' END AS Status
    FROM dbo.Expense AS e
    JOIN dbo.ExpenseCategory AS c ON e.CategoryID = c.CategoryID
    JOIN dbo.[User]        AS u1 ON e.CreatedBy  = u1.UserID
    LEFT JOIN dbo.[User]   AS u2 ON e.ApprovedBy = u2.UserID
    WHERE e.ExpenseDate BETWEEN @StartDate AND @EndDate
    ORDER BY e.ExpenseDate DESC;
END;
GO

-- 4) List pending payments across all users
CREATE PROCEDURE dbo.sp_GetPendingPayments
AS
BEGIN
    SET NOCOUNT ON;
    SELECT
      p.PaymentID,
      u.FirstName + ' ' + u.LastName AS Resident,
      p.Amount,
      p.PaymentDate,
      p.InvoiceNumber
    FROM dbo.Payment AS p
    JOIN dbo.[User]  AS u ON p.UserID = u.UserID
    WHERE p.Status = 0
    ORDER BY p.PaymentDate;
END;
GO
