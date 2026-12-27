# Data dictionary

## Old schema problems
- No PRIMARY KEY on every logical table? `books`, `members`, and `loans` have IDs, but foreign key relationships are absent.
- `title`, `author`, `name`, IDs and dates do not consistently have NOT NULL constraints.
- Dates are text and no ISO format constraint exists.
- No CHECK constraints for non-negative copies or active loan rules.

| Table | Column | Type | Key | Constraint | Meaning |
|---|---|---|---|---|---|
| books | id | INTEGER | PK | PRIMARY KEY | Unique book |
| books | title | TEXT | | NOT NULL, nonblank check | Book title |
| books | author | TEXT | | NOT NULL, nonblank check | Author name |
| books | copies | INTEGER | | NOT NULL, >= 0 | Available copies |
| members | id | INTEGER | PK | PRIMARY KEY | Unique member |
| members | name | TEXT | | NOT NULL, nonblank check | Member name |
| loans | id | INTEGER | PK | PRIMARY KEY | Unique loan |
| loans | book_id | INTEGER | FK | REFERENCES books(id), NOT NULL | Borrowed book |
| loans | member_id | INTEGER | FK | REFERENCES members(id), NOT NULL | Borrowing member |
| loans | issue_date | TEXT | | NOT NULL, ISO date | Issue date |
| loans | due_date | TEXT | | NOT NULL, ISO date | 14-day deadline |
| loans | return_date | TEXT | | nullable ISO date | Actual return date |
