from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field

class createCourse(BaseModel):
     code : str 
     name : str
     duration : int = Field(gt=0)
     fee : float = Field(ge=0)
class updateCourse(BaseModel):
     code : str | None = None
     name : str | None = None
     duration :  int | None  = Field(default=None,gt =0, validate_default=True)
     fee : float | None  = Field(default=None, ge=0, validate_default=True) 

app = FastAPI()

courses = [
{"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
{"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
{"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

@app.get("/courses")
def get_courses():
    if courses is None:
        raise HTTPException(status_code=404,detail="không có khóa học nào")
    else:
        return courses
@app.get("/courses/{course_id}")
def get_course(course_id: int):

    for course in courses:
        if course_id == course["id"]:
            return course
    else: 
        raise HTTPException(status_code=404,detail="Course not found")

@app.post('/courses')
def create_course(course: createCourse):

    
    if course is None:
      raise HTTPException(status_code=404,detail="không có khóa  học nào được truyền")
    max_id = 0
    for cour in courses:
        if max_id < cour["id"]:
            max_id = cour["id"]
        if cour["code"] == course.code:
           raise HTTPException(status_code=422,detail="sai định dạng dữ liệu")
    course_id = int(max_id + 1)
    new_course = {
        "id" : course_id,
        "code": course.code,
        "name": course.name,
        "duration": course.duration,
        "fee" : course.fee
    }
    courses.append(new_course)
    return courses
@app.put("/courses/{course_id}")
def update_course(course: updateCourse, course_id : int):
    for cour in courses: 
        if course_id == cour["id"]:
            if course.code is not None:
                cour["code"] = course.code
            if course.code is not None:
                cour["name"] = course.name
            if course.code is not None:
                cour["duration"] = course.duration
            if course.code is not None:
                cour["fee"] = course.fee
                  
    return courses
@app.delete("/courses/{course_id}")
def delete_course(course_id : int):
    for cour in courses:
        if cour["id"] == course_id:
            courses.remove(cour)
            break
    else:
        raise HTTPException(status_code=404, detail="không tìm thấy khóa học")





        
