from db import get_db, init_db, StudentData
from sqlalchemy.orm import Session
from validator import StudentCreate, StudentResponse, StudentUpdate
from fastapi import FastAPI, Depends, HTTPException
from typing import List

async def lifespan(app:FastAPI):
    print("Engine is gearing up")
    yield {"Database Engine":init_db()}
    print("Database engine turned off")
    
#APP
app = FastAPI(lifespan=lifespan)

#Routes:
@app.post("/get_students", response_model=StudentResponse, status_code=201)
def post(student: StudentCreate, db:Session = Depends(get_db)):
    try:
        new_student = StudentData(name=student.name,age=student.age,cgpa=student.cgpa)
        db.add(new_student)
        db.commit()
        db.refresh(new_student)
    except Exception as e:
        return {"messages":str(e)}
    return new_student

@app.get("/students", response_model=List[StudentResponse], status_code=201)
def get(db:Session = Depends(get_db)):
    students = db.query(StudentData).all()
    return list(students)

@app.put("/students/{student_id}", response_model=StudentResponse, status_code=201)
def put(student_id:int,data: StudentUpdate, db: Session=Depends(get_db)):
    
    student = db.query(StudentData).filter(StudentData.id==student_id).first()

    if not student:
        raise HTTPException(status_code=404, detail="Not Found")

    update_student = data.model_dump(exclude_unset=True)
    for field, value in update_student.items():
        setattr(student, field, value)
    
    db.commit()
    db.refresh(student)
    return student

@app.delete("/students/{student_id}", status_code=201)
def delete(student_id:int, db:Session = Depends(get_db)):
    student = db.query(StudentData).filter(StudentData.id==student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Not found")
    
    db.delete(student)
    db.commit()
    return {"message": "Deleted sucussfully"}