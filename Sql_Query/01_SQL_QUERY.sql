CREATE DATABASE CREDIT_RISK
GO
USE CREDIT_RISK
GO

ALTER TABLE TB_CREDIT_RISK
ALTER COLUMN person_emp_length FLOAT
GO
ALTER TABLE TB_CREDIT_RISK
ALTER COLUMN loan_int_rate FLOAT
GO
ALTER TABLE TB_CREDIT_RISK
ALTER COLUMN loan_percent_income FLOAT
GO


CREATE OR ALTER VIEW VW_CREDIT_RISK AS
SELECT
    person_age AS idade_cliente,
    person_income AS renda_anual,
    CASE
        WHEN person_home_ownership = 'RENT' THEN 'Aluguel'
        WHEN person_home_ownership = 'OWN' THEN 'Própria'
        WHEN person_home_ownership = 'MORTGAGE' THEN 'Financiada'
        ELSE 'Outros'
    END AS tipo_moradia,
    CASE
        WHEN person_emp_length > 60 THEN 0
        ELSE COALESCE(person_emp_length, 0)
    END AS tempo_emprego_anos,
    loan_intent AS motivo_emprestimo,
    loan_grade AS nota_emprestimo,
    loan_amnt AS valor_emprestimo,
    COALESCE(loan_int_rate, 0) AS taxa_juros,
    loan_status AS status_inadimplencia,
    ROUND((CAST(loan_amnt AS FLOAT) / NULLIF(person_income, 0)) * 100, 2) AS percentual_renda_comprometida,
    cb_person_default_on_file AS historico_inadimplencia,
    cb_person_cred_hist_length AS tempo_historico_credito,
    ROUND((person_income / 12), 2) AS renda_mensal_estimada,
    CASE
        WHEN person_age < 25 THEN 'Jovem (18-24)'
        WHEN person_age BETWEEN 25 AND 40 THEN 'Adulto (25-40)'
        WHEN person_age BETWEEN 41 AND 60 THEN 'Sênior (41-60)'
        ELSE 'Idoso (60+)'
    END AS faixa_etaria
FROM TB_CREDIT_RISK
GO