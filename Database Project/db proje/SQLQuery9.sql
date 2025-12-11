USE ApartmentManagement;
GO

-- 1) Role tablosu
CREATE TABLE dbo.Role (
    RoleID       INT           IDENTITY(1,1) PRIMARY KEY,
    Name         NVARCHAR(50)  NOT NULL UNIQUE,
    Description  NVARCHAR(200) NULL,
    CreatedAt    DATETIME2     NOT NULL DEFAULT GETDATE(),
    UpdatedAt    DATETIME2     NOT NULL DEFAULT GETDATE()
);
GO

-- 2) [User] tablosu
CREATE TABLE dbo.[User] (
    UserID       INT             IDENTITY(1,1) PRIMARY KEY,
    ApartmentID  INT             NOT NULL,
    FirstName    NVARCHAR(50)    NOT NULL,
    LastName     NVARCHAR(50)    NOT NULL,
    Email        NVARCHAR(100)   NOT NULL UNIQUE,
    Phone        NVARCHAR(20)    NULL,
    PasswordHash VARBINARY(256)  NOT NULL,
    Status       TINYINT         NOT NULL DEFAULT 1,
    CreatedAt    DATETIME2       NOT NULL DEFAULT GETDATE(),
    UpdatedAt    DATETIME2       NOT NULL DEFAULT GETDATE(),
    CONSTRAINT FK_User_Apartment
      FOREIGN KEY (ApartmentID)
      REFERENCES dbo.Apartment(ApartmentID)
);
GO

-- 3) UserRole tablosu
CREATE TABLE dbo.UserRole (
    UserRoleID   INT           IDENTITY(1,1) PRIMARY KEY,
    UserID       INT           NOT NULL,
    RoleID       INT           NOT NULL,
    AssignedAt   DATETIME2     NOT NULL DEFAULT GETDATE(),
    CONSTRAINT FK_UserRole_User
      FOREIGN KEY (UserID)
      REFERENCES dbo.[User](UserID),
    CONSTRAINT FK_UserRole_Role
      FOREIGN KEY (RoleID)
      REFERENCES dbo.Role(RoleID)
);
GO
