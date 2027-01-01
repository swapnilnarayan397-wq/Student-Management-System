# Student-Management-System
This is a student management system website
and we are fuckin doing it

## SQLite database

The project stores students in `students.db` next to `database.py`. Initialize
the tables once before using the database functions:

```python
from database import (
    add_student,
    delete_student,
    get_all_students,
    get_student,
    initialize_database,
    update_student,
)

initialize_database()
add_student(1001, "Asha", 19, [85.5, 90.0, 78.0])
student = get_student(1001)
```

Each student record has `student_id`, `name`, `age`, and a `marks` list.
`get_student` returns `None` when the ID is not found; `update_student` and
`delete_student` return `False` when no matching student exists. Duplicate
student IDs raise `sqlite3.IntegrityError`.
