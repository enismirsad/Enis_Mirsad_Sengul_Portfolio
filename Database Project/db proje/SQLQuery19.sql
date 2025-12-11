# Apartment Management System

## 1. Introduction
This database application supports managing apartment buildings, residents, dues, expenses, and financial reporting.

## 2. Prerequisites
- SQL Server 2019 (Express or higher)
- SQL Server Management Studio (SSMS)
- Windows Authentication access to `ApartmentManagement` DB

## 3. Setup & Installation
1. Run **CENG356_Term_Project.sql** script to create schema, tables, stored procedures, triggers, and sample data.
2. In SSMS:  
   ```sql
   USE master;
   GO
   RESTORE DATABASE ApartmentManagement
   FROM DISK = 'ApartmentManagement.bak';
   GO
