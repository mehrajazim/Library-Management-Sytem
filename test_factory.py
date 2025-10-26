from system import MemberFactory
from models import MemberType

student = MemberFactory.create_member(MemberType.STUDENT, "S01", "Alice", "alice@example.com", "010101010")
faculty = MemberFactory.create_member(MemberType.FACULTY, "F01", "Bob", "bob@example.com", "404404404")
regular = MemberFactory.create_member(MemberType.REGULAR, "R01", "Charlie", "charlie@example.com", "303303303")
