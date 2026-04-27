CREATE TABLE employees (
    id SERIAL PRIMARY KEY,
    name TEXT,
    manager_id INT REFERENCES employees(id)
);

-- Sample Data
INSERT INTO employees (id, name, manager_id) VALUES
(1, 'CEO', NULL),
(2, 'CTO', 1),
(3, 'Manager A', 2),
(4, 'Manager B', 2),
(5, 'Engineer 1', 3),
(6, 'Engineer 2', 3),
(7, 'Engineer 3', 4);