USE ApartmentManagement;
GO
SELECT name 
FROM sys.tables 
WHERE schema_name(schema_id) = 'dbo';
