# Phần 1:
# Lỗi 1: Quan hệ 1-1 
# Tên lỗi: Quan hệ 1-1 bị cấu hình thành 1-N.
# Vị trí:
# -profile = relationship("Profile", back_populates="student")
# -student_id = Column(Integer, ForeignKey("students.id"))
# Nguyên nhân: Thiếu uselist=False trong relationship và unique=True cho student_id, nên một Student có thể có nhiều Profile.
# Cách khắc phục:
# -Thêm uselist=False vào Student.profile.
# -Thêm unique=True vào Profile.student_id.

# Lỗi 2: Quan hệ 1-N 
# Tên lỗi: Sai cấu hình.
# Vị trí: students = relationship("Student", back_populates="department_id")
# Nguyên nhân: back_populates phải tham chiếu đến thuộc tính relationship, không phải cột department_id.
# Cách khắc phục: Đổi thành students = relationship("Student", back_populates="department")

# Lỗi 3: Quan hệ N-N 
# Tên lỗi: Thiếu cấu hình của bảng trung gian.
# Vị trí:
# courses = relationship("Course", back_populates="students")
# Nguyên nhân: Quan hệ N-N bắt buộc phải khai báo tham số secondary để chỉ bảng trung gian.
# Cách khắc phục: Thêm secondary=student_course vào relationship.

from sqlalchemy import Column, Integer, String, ForeignKey, Table
from sqlalchemy.orm import relationship
from database import Base

student_course = Table(
    "student_course",
    Base.metadata,
    Column("student_id", Integer, ForeignKey("students.id"), primary_key=True),
    Column("course_id", Integer, ForeignKey("courses.id"), primary_key=True)
)

class Department(Base):
    __tablename__ = "departments"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    students = relationship(
        "Student",
        back_populates="department"
    )

class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False)
    department_id = Column(
        Integer,
        ForeignKey("departments.id")
    )
    department = relationship(
        "Department",
        back_populates="students"
    )
    profile = relationship(
        "Profile",
        back_populates="student",
        uselist=False
    )
    courses = relationship(
        "Course",
        secondary=student_course,
        back_populates="students"
    )

class Profile(Base):
    __tablename__ = "profiles"
    id = Column(Integer, primary_key=True, index=True)
    bio = Column(String(255))
    student_id = Column(
        Integer,
        ForeignKey("students.id"),
        unique=True
    )
    student = relationship(
        "Student",
        back_populates="profile"
    )

class Course(Base):
    __tablename__ = "courses"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    students = relationship(
        "Student",
        secondary=student_course,
        back_populates="courses"
    )