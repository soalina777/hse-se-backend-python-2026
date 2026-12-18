-- PostgreSQL's entrypoint creates the database and owner from POSTGRES_*.
-- Django migrations are solely responsible for managing application tables.
CREATE SCHEMA IF NOT EXISTS comments AUTHORIZATION CURRENT_USER;
