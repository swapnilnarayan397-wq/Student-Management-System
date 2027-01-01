"""SQLite persistence for the student management system."""

import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Dict, Generator, List, Optional, Sequence, Union


DATABASE_PATH = Path(__file__).with_name("students.db")
DatabasePath = Union[str, Path]


@contextmanager
def _connection(database_path: DatabasePath) -> Generator[
    sqlite3.Connection, None, None
]:
    connection = sqlite3.connect(database_path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    try:
        with connection:
            yield connection
    finally:
        connection.close()


def initialize_database(database_path: DatabasePath = DATABASE_PATH) -> None:
    """Create the student and mark tables if they do not already exist."""
    with _connection(database_path) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS students (
                student_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                age INTEGER NOT NULL CHECK (age >= 0)
            )
            """
        )
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS student_marks (
                student_id INTEGER NOT NULL,
                subject_number INTEGER NOT NULL CHECK (subject_number > 0),
                mark REAL NOT NULL,
                PRIMARY KEY (student_id, subject_number),
                FOREIGN KEY (student_id) REFERENCES students(student_id)
                    ON DELETE CASCADE
            )
            """
        )


def _student_from_rows(rows: Sequence[sqlite3.Row]) -> Dict[str, Any]:
    first_row = rows[0]
    return {
        "student_id": first_row["student_id"],
        "name": first_row["name"],
        "age": first_row["age"],
        "marks": [
            row["mark"] for row in rows if row["subject_number"] is not None
        ],
    }


def add_student(
    student_id: int,
    name: str,
    age: int,
    marks: Sequence[float],
    database_path: DatabasePath = DATABASE_PATH,
) -> None:
    """Save a student and their marks. Duplicate IDs raise sqlite3.IntegrityError."""
    with _connection(database_path) as connection:
        connection.execute(
            "INSERT INTO students (student_id, name, age) VALUES (?, ?, ?)",
            (student_id, name, age),
        )
        connection.executemany(
            """
            INSERT INTO student_marks (student_id, subject_number, mark)
            VALUES (?, ?, ?)
            """,
            [
                (student_id, subject_number, mark)
                for subject_number, mark in enumerate(marks, start=1)
            ],
        )


def get_student(
    student_id: int, database_path: DatabasePath = DATABASE_PATH
) -> Optional[Dict[str, Any]]:
    """Return one student as a dict, or None if the ID does not exist."""
    with _connection(database_path) as connection:
        rows = connection.execute(
            """
            SELECT s.student_id, s.name, s.age,
                   m.subject_number, m.mark
            FROM students AS s
            LEFT JOIN student_marks AS m ON m.student_id = s.student_id
            WHERE s.student_id = ?
            ORDER BY m.subject_number
            """,
            (student_id,),
        ).fetchall()
    return _student_from_rows(rows) if rows else None


def get_all_students(
    database_path: DatabasePath = DATABASE_PATH,
) -> List[Dict[str, Any]]:
    """Return all students ordered by ID, each with their marks."""
    with _connection(database_path) as connection:
        rows = connection.execute(
            """
            SELECT s.student_id, s.name, s.age,
                   m.subject_number, m.mark
            FROM students AS s
            LEFT JOIN student_marks AS m ON m.student_id = s.student_id
            ORDER BY s.student_id, m.subject_number
            """
        ).fetchall()

    students = []
    current_rows = []
    current_student_id = None
    for row in rows:
        if current_rows and row["student_id"] != current_student_id:
            students.append(_student_from_rows(current_rows))
            current_rows = []
        current_student_id = row["student_id"]
        current_rows.append(row)
    if current_rows:
        students.append(_student_from_rows(current_rows))
    return students


def update_student(
    student_id: int,
    name: str,
    age: int,
    marks: Sequence[float],
    database_path: DatabasePath = DATABASE_PATH,
) -> bool:
    """Replace a student's details and marks; return False if the ID is absent."""
    with _connection(database_path) as connection:
        cursor = connection.execute(
            "UPDATE students SET name = ?, age = ? WHERE student_id = ?",
            (name, age, student_id),
        )
        if cursor.rowcount == 0:
            return False

        connection.execute(
            "DELETE FROM student_marks WHERE student_id = ?", (student_id,)
        )
        connection.executemany(
            """
            INSERT INTO student_marks (student_id, subject_number, mark)
            VALUES (?, ?, ?)
            """,
            [
                (student_id, subject_number, mark)
                for subject_number, mark in enumerate(marks, start=1)
            ],
        )
    return True


def delete_student(
    student_id: int, database_path: DatabasePath = DATABASE_PATH
) -> bool:
    """Delete a student and their marks; return False if the ID is absent."""
    with _connection(database_path) as connection:
        cursor = connection.execute(
            "DELETE FROM students WHERE student_id = ?", (student_id,)
        )
    return cursor.rowcount > 0