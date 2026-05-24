import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

COURSE_DATA = "courses.json"


def read_data():
    try:
        with open(COURSE_DATA, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def write_data(courses):
    with open(COURSE_DATA, "w", encoding="utf-8") as f:
        json.dump(courses, f, ensure_ascii=False, indent=2)


class CourseItem(BaseModel):
    course_name: str
    year: str
    semester: str
    grade: str


@app.get("/courses")
def get_all_courses():
    try:
        result = read_data()
        return result
    except Exception as err:
        raise HTTPException(status_code=500, detail=str(err))


@app.post("/courses")
def create_course(item: CourseItem):
    try:
        current = read_data()
        entry = {
            "course_name": item.course_name,
            "year": item.year,
            "semester": item.semester,
            "grade": item.grade,
        }
        current.append(entry)
        write_data(current)
        return {"message": "과목이 추가되었습니다", "course": entry}
    except Exception as err:
        raise HTTPException(status_code=500, detail=str(err))