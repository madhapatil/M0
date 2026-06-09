create table orders (id integer, customer_id text, amount real, status text);
create table holds (id integer, customer_id text, reason text, created_at text);
-- No indexes, constraints, or migration history source of truth.
