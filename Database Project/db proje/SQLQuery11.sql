USE ApartmentManagement;
GO

-- 1) Buildings
INSERT INTO dbo.Building (Name, Address)
VALUES 
  ('Central Plaza', '123 Main Street'),
  ('River View',   '456 River Road');
GO

-- 2) Apartments
INSERT INTO dbo.Apartment (BuildingID, UnitNumber, Floor)
VALUES
  (1, 'A101', 1),
  (1, 'A102', 1),
  (2, 'B201', 2);
GO

-- 3) Roles
INSERT INTO dbo.Role (Name, Description)
VALUES
  ('Manager',           'Building manager with full rights'),
  ('Assistant Manager', 'Assists manager and approves medium expenses'),
  ('Controller',        'Audits financial records'),
  ('Resident',          'Regular apartment resident');
GO

-- 4) Users
-- PasswordHash için örnek: SHA-256 ile hash üreten fonksiyon
INSERT INTO dbo.[User] (ApartmentID, FirstName, LastName, Email, Phone, PasswordHash)
VALUES
  (1, 'Alice', 'Wong', 'alice.wong@example.com', '555-1000', HASHBYTES('SHA2_256','P@ssw0rd')),
  (2, 'Bob',   'Smith','bob.smith@example.com',   '555-2000', HASHBYTES('SHA2_256','Secret123'));
GO

-- 5) UserRole atamalarý
INSERT INTO dbo.UserRole (UserID, RoleID)
VALUES
  (1, 1),  -- Alice = Manager
  (2, 4);  -- Bob   = Resident
GO

-- 6) Expense Categories
INSERT INTO dbo.ExpenseCategory (Name, Description)
VALUES
  ('Utilities',  'Electricity, water, gas bills'),
  ('Maintenance','Routine building maintenance'),
  ('Repair',     'One-time repair works'),
  ('Staff Salary','Personnel payments');
GO

-- 7) Expenses
INSERT INTO dbo.Expense (CategoryID, Amount, Description, ExpenseDate, CreatedBy)
VALUES
  (1, 1500.00, 'Monthly electricity bill', '2025-05-01', 1),
  (3, 6000.00, 'Elevator repair',         '2025-04-15', 1);
GO

-- 8) Payments
INSERT INTO dbo.Payment (UserID, Amount, Method, InvoiceNumber)
VALUES
  (1, 1000.00, 'Credit Card', 'INV-0001'),
  (2, 500.00,  'Cash',        'INV-0002');
GO
