UPDATE dbo.Building
  SET Name = Name + ' (v2)'
WHERE BuildingID = 1;

SELECT BuildingID, CreatedAt, UpdatedAt
  FROM dbo.Building
 WHERE BuildingID = 1;
