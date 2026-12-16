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

GRADE_FOR_FLOOR = {
    1: (Grade.MS,),
    2: (Grade.MS, Grade.C),
    3: (Grade.C,),
    4: (Grade.VS,),
    5: (Grade.GS,)
}
