-- SQL practice for interviews. Works in SQLite, PostgreSQL and MySQL 8+.
-- Run in SQLite:  sqlite3 practice.db < sql_practice.sql
-- Try each question before reading the query below it.

CREATE TABLE departments (id INTEGER PRIMARY KEY, name VARCHAR(40));
CREATE TABLE employees (
  id INTEGER PRIMARY KEY, name VARCHAR(40), dept_id INTEGER,
  manager_id INTEGER, salary INTEGER, joined DATE);
CREATE TABLE sales (id INTEGER PRIMARY KEY, emp_id INTEGER, amount INTEGER, sold_on DATE);

INSERT INTO departments VALUES (1,'Engineering'),(2,'Sales'),(3,'HR');
INSERT INTO employees VALUES
 (1,'Asha',1,NULL,90000,'2020-01-10'),(2,'Bilal',1,1,70000,'2021-03-15'),
 (3,'Chitra',1,1,95000,'2022-07-01'),(4,'Dev',2,1,50000,'2021-11-20'),
 (5,'Esha',2,4,50000,'2023-02-05'),(6,'Farid',NULL,1,40000,'2024-06-30');
INSERT INTO sales VALUES (1,4,300,'2026-01-05'),(2,4,200,'2026-01-20'),
 (3,5,700,'2026-01-22'),(4,4,400,'2026-02-02'),(5,5,100,'2026-02-10');

-- Q1. Employees with their department, including those with none.
SELECT e.name, d.name AS department
FROM employees e LEFT JOIN departments d ON d.id = e.dept_id ORDER BY e.id;

-- Q2. Departments that have no employees.
SELECT d.name FROM departments d
LEFT JOIN employees e ON e.dept_id = d.id WHERE e.id IS NULL;

-- Q3. Departments with an average salary above 60000.
SELECT d.name, AVG(e.salary) AS avg_salary FROM departments d
JOIN employees e ON e.dept_id = d.id GROUP BY d.name HAVING AVG(e.salary) > 60000;

-- Q4. Second highest distinct salary.
SELECT MAX(salary) AS second_highest FROM employees
WHERE salary < (SELECT MAX(salary) FROM employees);

-- Q5. Employees who earn more than their manager.
SELECT e.name FROM employees e JOIN employees m ON m.id = e.manager_id
WHERE e.salary > m.salary;

-- Q6. Top earner in each department, keeping ties.
SELECT department, name, salary FROM (
  SELECT d.name AS department, e.name, e.salary,
         RANK() OVER (PARTITION BY e.dept_id ORDER BY e.salary DESC) AS r
  FROM employees e JOIN departments d ON d.id = e.dept_id) ranked
WHERE r = 1 ORDER BY department, name;

-- Q7. Running total of sales by date.
SELECT sold_on, amount, SUM(amount) OVER (ORDER BY sold_on, id) AS running_total FROM sales;

-- Q8. Each sale compared with that person's previous sale.
SELECT emp_id, sold_on, amount,
       amount - LAG(amount) OVER (PARTITION BY emp_id ORDER BY sold_on) AS change_from_last
FROM sales ORDER BY emp_id, sold_on;

-- Q9. Salaries that appear more than once.
SELECT salary, COUNT(*) AS people FROM employees GROUP BY salary HAVING COUNT(*) > 1;

-- Q10. Employees with no sales. NOT EXISTS stays correct when NULLs are present.
SELECT e.name FROM employees e
WHERE NOT EXISTS (SELECT 1 FROM sales s WHERE s.emp_id = e.id) ORDER BY e.id;
