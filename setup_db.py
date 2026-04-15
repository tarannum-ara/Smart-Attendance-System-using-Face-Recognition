import sqlite3
import os
import shutil

# Backup old database if it exists
db_dir = 'db'
db_path = os.path.join(db_dir, 'face_recognizer.db')
if os.path.exists(db_path):
    backup_path = os.path.join(db_dir, 'face_recognizer_backup.db')
    shutil.copy2(db_path, backup_path)
    print(f"Backed up existing database to {backup_path}")
    os.remove(db_path)
    print("Removed old database file")

# Create the db directory if it doesn't exist
os.makedirs(db_dir, exist_ok=True)

# Connect to the database
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Create the student table with the correct column names
cursor.execute('''
CREATE TABLE IF NOT EXISTS student (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER UNIQUE,
    Name TEXT,
    Roll TEXT,
    Dep TEXT
)
''')

# Get the IDs from the training data
data_dir = "data"
student_ids = set()
if os.path.exists(data_dir):
    for img_name in os.listdir(data_dir):
        try:
            # Expected format: user.ID.sequence.jpg
            id_part = img_name.split('.')[1]
            student_id = int(id_part)
            student_ids.add(student_id)
        except Exception as e:
            print(f"Error parsing filename {img_name}: {e}")

# Insert sample data for each ID found in the training data
for student_id in student_ids:
    try:
        cursor.execute('''
        INSERT OR IGNORE INTO student (student_id, Name, Roll, Dep)
        VALUES (?, ?, ?, ?)
        ''', (student_id, f"Student {student_id}", f"CS{student_id}", "Computer Science"))
        print(f"Added entry for student ID: {student_id}")
    except Exception as e:
        print(f"Error inserting {student_id}: {e}")

# If no IDs were found, add at least one sample record
if not student_ids:
    cursor.execute('''
    INSERT OR IGNORE INTO student (student_id, Name, Roll, Dep)
    VALUES (?, ?, ?, ?)
    ''', (25382, "Sample User", "CS101", "Computer Science"))
    print("Added default sample user with ID 25382")

# Commit changes and close connection
conn.commit()
conn.close()

print("Database setup completed successfully!")

# Now let's verify the database
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = cursor.fetchall()
print("\nTables in the database:")
for table in tables:
    print(table[0])

print("\nVerifying student table structure:")
cursor.execute("PRAGMA table_info(student)")
columns = cursor.fetchall()
for column in columns:
    print(f"  {column[1]} ({column[2]})")

print("\nVerifying data in student table:")
cursor.execute("SELECT * FROM student")
rows = cursor.fetchall()
for row in rows:
    print(f"  {row}")

conn.close() 