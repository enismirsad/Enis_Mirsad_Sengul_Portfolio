USE ApartmentManagement;
GO

-- Eðer zaten varsa silip yeniden oluþturmak isterseniz
-- DROP TABLE IF EXISTS dbo.Building;
-- GO

CREATE TABLE dbo.Building (
    BuildingID INT IDENTITY(1,1) PRIMARY KEY,
    Name       NVARCHAR(100)   NOT NULL,
    Address    NVARCHAR(200)   NOT NULL,
    CreatedAt  DATETIME2       NOT NULL DEFAULT GETDATE(),
    UpdatedAt  DATETIME2       NOT NULL DEFAULT GETDATE()
);
GO
