-- 1. Table Create
CREATE TABLE employees (
  id INT,
  name VARCHAR(50),
  salary INT,
  months INT,
  department VARCHAR(50)
);

-- 2. Data Insert
INSERT INTO employees VALUES
(1, 'Pushpa', 5000, 8, 'Data'),
(2, 'Sai', 3000, 12, 'Python'),
(3, 'Anitha', 2000, 5, 'Data'),
(4, 'Ravi', 7000, 15, 'AI'),
(5, 'Divya', 4500, 9, 'Data');

-- 3. Salary 2000 kanna ekkuva unna vallu
SELECT * FROM employees WHERE salary > 2000;

-- 4. Months 10 kanna thakkuva unna vallu
SELECT name, salary FROM employees WHERE months < 10;

-- 5. Department wise average salary
SELECT department, AVG(salary) as avg_salary
FROM employees GROUP BY department;

-- 6. Highest salary evaridi?
SELECT name, MAX(salary) FROM employees;

-- 7. Salary order lo
SELECT * FROM employees ORDER BY salary DESC;