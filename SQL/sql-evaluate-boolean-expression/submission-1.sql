-- Write your query below

select e.*, 
(
        (e.operator = '>' AND l_var.value > r_var.value) OR
        (e.operator = '<' AND l_var.value < r_var.value) OR
        (e.operator = '=' AND l_var.value = r_var.value)
    ) AS value
from expressions as e 
join variables as l_var on e.left_operand = l_Var.name
join variables as r_var on e.right_operand = r_Var.name

