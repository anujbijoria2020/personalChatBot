
from pydantic import BaseModel, Field, HttpUrl
from typing import Optional


class PersonalInfo(BaseModel):
    name: str
    headline: str
    bio: str
    location: Optional[str] = None
    github: Optional[HttpUrl] = None
    linkedin: Optional[HttpUrl] = None
    portfolio: Optional[HttpUrl] = None


class Education(BaseModel):
    degree: str
    branch: str
    college: str
    university: Optional[str] = None
    graduation_year: int
    cgpa: Optional[float] = None


class Project(BaseModel):
    name: str
    description: str
    technologies: list[str]
    features: list[str] = Field(default_factory=list)
    github_url: Optional[HttpUrl] = None
    live_url: Optional[HttpUrl] = None


class Experience(BaseModel):
    company: str
    role: str
    description: str
    duration: Optional[str] = None
    technologies: list[str] = Field(default_factory=list)


class Skills(BaseModel):
    programming_languages: list[str] = Field(default_factory=list)
    frontend: list[str] = Field(default_factory=list)
    backend: list[str] = Field(default_factory=list)
    databases: list[str] = Field(default_factory=list)
    tools: list[str] = Field(default_factory=list)


class Achievement(BaseModel):
    title: str
    description: Optional[str] = None


class PortfolioProfile(BaseModel):
    personal_info: PersonalInfo
    education: list[Education]
    projects: list[Project]
    experience: list[Experience] = Field(default_factory=list)
    skills: Skills
    achievements: list[Achievement] = Field(default_factory=list)


