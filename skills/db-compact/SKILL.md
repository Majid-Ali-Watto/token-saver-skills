---
name: db-compact
description: >-
  Query databases with compact output: schema of one table before querying, chosen columns, row limits, counts and
  aggregates instead of dumps, plain machine-readable formats. Use with SQLite, PostgreSQL, MySQL/MariaDB or SQL
  Server (sqlcmd), from the command line, a Docker container or a database MCP server.
---

# Databases with small output

`SELECT *` on a real table, or a full schema dump, can be enormous. Learn the shape, then ask for exactly what you
need.

## Rules

- Schema of the one table you need, not the whole database.
- Never `SELECT *` without a limit. Name the columns; cap wide text with `substr(col, 1, 100)` (SQL Server:
  `LEFT(col, 100)`).
- Start with `COUNT(*)` or `GROUP BY` to see the size and shape, then fetch a few example rows.
- Always a row limit: `LIMIT 20` (SQL Server: `SELECT TOP 20`).
- Read-only by default. Ask before `INSERT`, `UPDATE`, `DELETE`, DDL or anything on a production database. Prefer a
  read-only connection or a read-only MCP access mode when one exists.
- Do not print secret columns (password hashes, tokens, keys); leave them out of the column list.

## Shape first

```sql
SELECT COUNT(*) FROM orders;
SELECT status, COUNT(*) FROM orders GROUP BY status ORDER BY 2 DESC;
SELECT MIN(created_at), MAX(created_at) FROM orders;
```

## SQLite

```bash
sqlite3 -readonly db.sqlite '.tables'
sqlite3 -readonly db.sqlite '.schema orders'
sqlite3 -readonly -header -separator ' | ' db.sqlite "SELECT id, status, substr(note,1,80) FROM orders ORDER BY id DESC LIMIT 20;"
```

## PostgreSQL

```bash
psql "$DATABASE_URL" -c '\dt'                         # tables
psql "$DATABASE_URL" -c '\d orders'                   # one table
psql "$DATABASE_URL" -AtF ' | ' -c "SELECT id, status FROM orders ORDER BY id DESC LIMIT 20"
```

(`-A` unaligned, `-t` no header/footer, `-F` separator: far fewer tokens than the boxed table.)

## MySQL / MariaDB

```bash
mysql -e 'SHOW TABLES' db
mysql -e 'DESCRIBE orders' db
mysql -B -e 'SELECT id, status FROM orders ORDER BY id DESC LIMIT 20' db     # -B: tab-separated, no box
```

## SQL Server (sqlcmd)

```bash
sqlcmd -S host -d db -W -s '|' -Q "SET NOCOUNT ON; SELECT TOP 20 id, status FROM dbo.orders ORDER BY id DESC"
sqlcmd -S host -d db -W -s '|' -Q "SET NOCOUNT ON; SELECT COLUMN_NAME, DATA_TYPE, IS_NULLABLE FROM INFORMATION_SCHEMA.COLUMNS WHERE TABLE_NAME = 'orders'"
```

(`-W` trims the padding, `SET NOCOUNT ON` drops the "rows affected" lines.)

## In Docker

Run the same client inside the container: `docker exec <db> psql -U <user> -d <db> -AtF ' | ' -c "..."`,
`docker exec <db> mysql -u<user> -p"$PW" -B -e "..." <db>`, `docker exec <db> /opt/mssql-tools18/bin/sqlcmd ...`.

## Through a database MCP server

Use its schema tools (`list_tables`, `describe_table`) before querying, put `LIMIT` in your SQL even if the server
caps rows, and select columns rather than `*`.
