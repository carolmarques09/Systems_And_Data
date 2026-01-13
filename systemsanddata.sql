CREATE DATABASE systemsanddata;

USE systemsanddata;

SELECT * FROM accounts_anonymized;
SELECT * FROM support_cases_anonymized;

SELECT * FROM support_cases_anonymized WHERE case_status = 'closed';