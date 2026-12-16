\pset format unaligned
\pset tuples_only on
select json_build_object('id',id,'section',section,'type',type,'order',"order",'fields',fields,'voice',voice,'style',style) from blocks where book_id='23515b47-d774-4326-8f19-2f66425418a0' and deleted_at is null order by "order",id;
