-- Write your query below

select student_id, exam_id, score from (select student_id, exam_id, score, dense_rank() over(partition by student_id order By score desc , exam_id ) as drank 
from exam_results) where drank = 1 ORDER BY student_id;
