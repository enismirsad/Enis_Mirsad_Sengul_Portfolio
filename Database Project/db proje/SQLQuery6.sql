USE ApartmentManagement;
GO

-- Eðer yarým kalmýþ bir Apartment tablonuz varsa silin
-- DROP TABLE IF EXISTS dbo.Apartment;
-- GO

CREATE TABLE dbo.Apartment (
    ApartmentID INT          IDENTITY(1,1) PRIMARY KEY,
    BuildingID  INT          NOT NULL,
    UnitNumber  NVARCHAR(20) NOT NULL,
    Floor       INT          NOT NULL,
    CreatedAt   DATETIME2    NOT NULL DEFAULT GETDATE(),
    UpdatedAt   DATETIME2    NOT NULL DEFAULT GETDATE(),
    CONSTRAINT FK_Apartment_Building
      FOREIGN KEY (BuildingID)
      REFERENCES dbo.Building(BuildingID)
);
GO
