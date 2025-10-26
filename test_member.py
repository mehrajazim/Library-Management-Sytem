# test_member.py
from models import StudentMember, FacultyMember

student = StudentMember("S01", "Alice", "alice@email.com", "010101010")
faculty = FacultyMember("F01", "Dr. Bob", "bob@email.com", "020202020")
print(student)
print(faculty)
print(student.can_borrow())
