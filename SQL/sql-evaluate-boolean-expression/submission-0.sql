-- Write your query below

select e.*, 
CASE e.operator
    when '>' then l_var.value > r_var.value
    when '<' then l_var.value < r_var.value
    else l_var.value = r_var.value
END AS value
from expressions as e 
join variables as l_var on e.left_operand = l_Var.name
join variables as r_var on e.right_operand = r_Var.name

