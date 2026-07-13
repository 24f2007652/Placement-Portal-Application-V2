from enum import Enum as PyEnum
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Date, Integer, String, ForeignKey, Column, DateTime, Enum,func,FLOAT,Boolean
from sqlalchemy.orm import relationship

db = SQLAlchemy();

class Role(PyEnum):
    admin = "admin"
    company="company"
    student="student"

class ApprovalStatus(PyEnum):
    pending = "pending"
    approved = "approved"
    rejected = "rejected"
    shortlisted = "shortlisted"
    interview = "interview"
    placed = "placed"
    

class BlacklistStatus(PyEnum):
    blacklisted = "blacklisted"
    not_blacklisted = "not_blacklisted"
    
class Branch(PyEnum):
    computer = "computer"
    mechanical = "mechanical"
    civil = "civil"
    it = "it"
    AI_ML = "AI_ML"
    data_science = "data_science"


class User(db.Model):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String(50), nullable=False, unique=True);
    password = Column(String(200), nullable=False);
    role = Column(Enum(Role, native_enum=False), nullable=False) #native_enum = false tells sqlalchemy to stroe roles as strings.

    
    #RABC #one to one relatioship
    admin = relationship("Admin", backref="user", uselist=False)
    company = relationship("Company", backref="user", uselist=False)
    student = relationship("Student", backref="user", uselist=False)

class Admin(db.Model):
    
    __tablename__ = "admin"
    
    admin_id =  Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column( Integer, ForeignKey("users.id"), unique=True, nullable=False)


class Company(db.Model):
    __tablename__ = "company"
    company_id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column( Integer, ForeignKey("users.id"), unique=True, nullable=False)
    company_name = Column(String(255), nullable=False)
    hr_contact = Column(String(20))
    profile = Column(String(255))
    location= Column(String(255), default="No location")
    website = Column(String(100), nullable=False, default="no website")
    
    blacklist_status = Column(Boolean, default=False, nullable=False)
    approval_status = Column(Enum(ApprovalStatus, native_enum=False), nullable= False, default=ApprovalStatus.pending)
    
    #one to many
    job_position = relationship("Job_position", backref="company")
    placement = relationship("Placement", backref="company")
    
    
    def to_dict(self):
        return{
            'company_id' : self.company_id,
            'company_name' : self.company_name,
            'hr_contact' : self.hr_contact,
            'profile' : self.profile,
            'location' : self.location,
            'website' : self.website,
            'approval_status' : self.approval_status.value,
            'blacklist_status' : self.blacklist_status
             
        }
    
class Student(db.Model):
    __tablename__ = "student"
    student_id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column( Integer, ForeignKey("users.id"), unique=True, nullable=False)
    name = Column(String(255), nullable=False)
    education = Column(String(255), nullable=False)
    branch = Column(Enum(Branch, native_enum = False), nullable=False)
    skills = Column(String(255), nullable=False)
    resume_link = Column(String(255), nullable=False)
    blacklist_status = Column(Boolean, default=False, nullable=False)
    CGPA = Column(Integer)
    year = Column(Integer)
    


    
    #one to many
    application = relationship("Application", backref="student", cascade="all, delete-orphan")

    def to_dict(self):
        return{
            'student_email' : self.user.email,
            'student_password' : self.user.password,
            'student_id' : self.student_id,
            'student_name' : self.name,
            'education' : self.education,
            'branch' : self.branch.value,
            'skills' : self.skills,
            'resume_link' : self.resume_link,
            'blacklist_status' : self.blacklist_status,
            'CGPA' : self.CGPA,
            'year' : self.year
        }
class Job_position(db.Model):
    __tablename__ = "job_position"
    job_id = Column(Integer, primary_key=True, autoincrement=True)
    company_id = Column(Integer, ForeignKey("company.company_id"), nullable=False)
    title = Column(String(100), nullable=False)
    salary = Column(FLOAT, nullable=False)
    job_description = Column(String(255))
    
    #one to many
    placement = relationship("Placement", backref="job_position")

    
class Application (db.Model):
    __tablename__ = "application"
    application_id =  Column(Integer, primary_key=True, autoincrement=True)
    student_id = Column(Integer, ForeignKey("student.student_id"), nullable=False)
    placement_id = Column(Integer, ForeignKey("placement.placement_id"),  nullable=False)
    status = Column(Enum(ApprovalStatus, native_enum = False), default=ApprovalStatus.pending)
    date = Column(Date, default=func.current_date())
    feedback = Column(String(255), default="No feedback provided")
    interview_date = Column(Date, nullable=True)
    offer_letter_link = Column(String(255), nullable=True)
    blacklist_status = Column(Boolean, default=False)
    def to_dict(self):
        return {
            'application_id': self.application_id,
            'student_id': self.student_id,
            'student_name': self.student.name ,
            'student_education': self.student.education ,
            'student_branch': self.student.branch.value ,
            'placement_id': self.placement_id,
            'status': self.status.value,
            'date': self.date.isoformat() ,
            'job_title': self.placement.job_position.title , 
            'job_description' : self.placement.job_position.job_description,
            'salary' : self.placement.job_position.salary,
            'application_feedback': self.feedback,
            'interview_date': self.interview_date.isoformat() if self.interview_date else None,
            'company_name': self.placement.company.company_name,
            'feedback': self.feedback,
            'company_blacklist_status': self.placement.company.blacklist_status,
            'resume_link': self.student.resume_link,
            'offer_letter_link': self.offer_letter_link,
            'student_cgpa': self.student.CGPA,
            'student_year': self.student.year,
            'blacklist_status': self.blacklist_status
        }

    
class Placement(db.Model):
    __tablename__ = "placement"
    placement_id =  Column(Integer, primary_key= True, autoincrement= True)
    company_id = Column(Integer, ForeignKey("company.company_id"), nullable=False)
    job_id = Column(Integer, ForeignKey("job_position.job_id"), nullable=False)
    joining_date= Column(Date, nullable=False)
    blacklist_status =  Column(Boolean, default=False, nullable=False)
    skill_required= Column(String(255), nullable=False)
    status =  Column(Boolean, default=True, nullable=False)

    created_at =Column(Date, default=func.current_date())
    
    #eligibility criteruia
    CGPA = Column(Integer)
    year = Column(Integer)
    branch = Column(Enum(Branch, native_enum = False), nullable=False)
    
    application_deadline = Column(Date)
    
    #one to many
    application = relationship("Application", backref="placement", cascade="all, delete-orphan")
    
    def to_dict(self):
        return {
            'placement_id': self.placement_id,
            'company_id': self.company_id,
            'company_name': self.company.company_name ,
            'job_id': self.job_id,
            'job_title': self.job_position.title ,
            'job_salary': self.job_position.salary ,
            'job_description': self.job_position.job_description ,
            'joining_date': self.joining_date.isoformat(),
            'blacklist_status': self.blacklist_status,
            'skill_required': self.skill_required,
            'status': self.status,
            'CGPA': self.CGPA,
            'year': self.year,
            'branch': self.branch.value,
            'application_deadline': self.application_deadline.isoformat(),
            'applications_count': len(self.application) #type: ignore
        }

