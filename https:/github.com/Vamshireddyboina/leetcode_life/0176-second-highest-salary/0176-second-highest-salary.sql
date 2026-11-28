# Write your MySQL query statement below
select MAX(salary)  as SecondHighestSalary from Employee where salary < (select max(salary) from Employee);

-- SELECT MAX(salary) AS SecondHighestSalary
-- FROM Employee
-- WHERE salary < (SELECT MAX(salary) FROM Employee);