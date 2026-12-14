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


NUMBER_OF_PLACES_BY_GRADE = {
    Grade.MS: 8,
    Grade.C: 4,
    Grade.VS: 2,
    Grade.GS: 1
}
