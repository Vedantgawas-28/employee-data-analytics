-- 1. Department-wise Employee Count
SELECT department, COUNT(*) AS employee_count
FROM employees
GROUP BY department;

-- 2. Average Salary per Department
SELECT department, ROUND(AVG(salary), 2) AS avg_salary
FROM employees
GROUP BY department;

-- 3. Highest Paid Employee
SELECT name, salary
FROM employees
ORDER BY salary DESC
LIMIT 1;

-- 4. Second Highest Salary
SELECT MAX(salary)
FROM employees
WHERE salary < (SELECT MAX(salary) FROM employees);

-- 5. Employees with More than 5 Years Experience
SELECT name, experience
FROM employees
WHERE experience > 5;

-- 6. Salary Ranking (Window Function)
SELECT name, department, salary,
       DENSE_RANK() OVER (ORDER BY salary DESC) AS salary_rank
FROM employees;
