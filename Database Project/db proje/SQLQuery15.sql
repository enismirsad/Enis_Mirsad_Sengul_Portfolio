USE ApartmentManagement;
GO

-- a) Alice’in ödeme geçmiþi (UserID = 1)
EXEC dbo.sp_GetUserPaymentHistory @UserID = 1;
GO

-- b) “Utilities” kategorisindeki giderler (CategoryID = 1)
EXEC dbo.sp_GetExpensesByCategory @CategoryID = 1;
GO

-- c) 2025-04-01 ile 2025-05-31 arasýndaki tüm giderler
EXEC dbo.sp_GetExpensesBetweenDates @StartDate = '2025-04-01', @EndDate = '2025-05-31';
GO

-- d) Henüz tamamlanmamýþ (pending) ödemeler
EXEC dbo.sp_GetPendingPayments;
GO
