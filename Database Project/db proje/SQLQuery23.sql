USE ApartmentManagement;
GO
SELECT name AS TableName
  FROM sys.tables
  WHERE schema_name(schema_id) = 'dbo';
