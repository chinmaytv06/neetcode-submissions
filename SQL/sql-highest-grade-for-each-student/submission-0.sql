-- Write your query below
select distinct on (student_id) student_id,exam_id,score from exam_results
order by student_id Asc,score Desc,exam_id Asc
