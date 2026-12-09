from enum import StrEnum


class Department(StrEnum):
    EDUCATION = "education"
    ENGINEERING = "engineering"
    ADMINISTRATION = "administration"


class Grade(StrEnum):
    GS = "gs"
    VS = "vs"
    C = "c"
    MS = "ms"
