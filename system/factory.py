from models.member import Member, StudentMember, FacultyMember, RegularMember, MemberType

class MemberFactory:
    @staticmethod
    def create_member(
        member_type: MemberType, member_id: str, name: str, email: str, phone: str
    ) -> Member:
        if member_type == MemberType.STUDENT:
            return StudentMember(member_id, name, email, phone)
        elif member_type == MemberType.FACULTY:
            return FacultyMember(member_id, name, email, phone)
        elif member_type == MemberType.REGULAR:
            return RegularMember(member_id, name, email, phone)
        else:
            raise ValueError(f"Unknown member type '{member_type}'")
