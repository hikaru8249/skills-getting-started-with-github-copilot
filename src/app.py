"""
High School Management System API

A super simple FastAPI application that allows students to view and sign up
for extracurricular activities at Mergington High School.
"""

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
import os
from pathlib import Path

app = FastAPI(title="マージントン高校課外活動API",
              description="課外活動の一覧表示と申し込みを行うAPI")

# Mount the static files directory
current_dir = Path(__file__).parent
app.mount("/static", StaticFiles(directory=os.path.join(Path(__file__).parent,
          "static")), name="static")

# In-memory activity database
activities = {
    "チェス部": {
        "description": "チェスの戦略を学び、トーナメントで競い合います",
        "schedule": "毎週金曜日 15:30 - 17:00",
        "max_participants": 12,
        "participants": ["michael@mergington.edu", "daniel@mergington.edu"]
    },
    "プログラミング教室": {
        "description": "プログラミングの基礎を学び、ソフトウェアプロジェクトを作成します",
        "schedule": "毎週火曜日・木曜日 15:30 - 16:30",
        "max_participants": 20,
        "participants": ["emma@mergington.edu", "sophia@mergington.edu"]
    },
    "体育の授業": {
        "description": "スポーツや身体活動を通して体力づくりを行います",
        "schedule": "毎週月曜日・水曜日・金曜日 14:00 - 15:00",
        "max_participants": 30,
        "participants": ["john@mergington.edu", "olivia@mergington.edu"]
    },
    "サッカー部": {
        "description": "サッカーの技術を練習し、試合で競い合います",
        "schedule": "毎週月曜日・木曜日 16:00 - 17:30",
        "max_participants": 22,
        "participants": []
    },
    "バスケットボール部": {
        "description": "バスケットボールの技術を磨き、チーム戦に挑戦します",
        "schedule": "毎週火曜日・金曜日 16:00 - 17:30",
        "max_participants": 15,
        "participants": []
    },
    "美術部": {
        "description": "デッサンや絵画など、さまざまな視覚表現を学びます",
        "schedule": "毎週水曜日 15:30 - 17:00",
        "max_participants": 18,
        "participants": []
    },
    "演劇部": {
        "description": "演技を学び、学校での公演に向けて練習します",
        "schedule": "毎週木曜日 15:30 - 17:30",
        "max_participants": 20,
        "participants": []
    },
    "ディベート部": {
        "description": "ディベートを通して発表力と論理的な議論力を育てます",
        "schedule": "毎週月曜日 15:00 - 17:00",
        "max_participants": 16,
        "participants": []
    },
    "科学部": {
        "description": "実験を行い、科学の概念やプロジェクトを探究します",
        "schedule": "毎週金曜日 15:30 - 17:00",
        "max_participants": 20,
        "participants": []
    }
}


@app.get("/")
def root():
    return RedirectResponse(url="/static/index.html")


@app.get("/activities")
def get_activities():
    return activities


@app.post("/activities/{activity_name}/signup")
def signup_for_activity(activity_name: str, email: str):
    """Sign up a student for an activity"""
    # Validate activity exists
    if activity_name not in activities:
        raise HTTPException(status_code=404, detail="活動が見つかりません")

    # Get the specific activity
    activity = activities[activity_name]

    # Validate student is not already signed up
    if email in activity["participants"]:
        raise HTTPException(status_code=400, detail="この学生はすでにこの活動に申し込んでいます")
    
    # Add student
    activity["participants"].append(email)
    return {"message": f"{email} さんを {activity_name} に申し込みました"}


@app.delete("/activities/{activity_name}/signup")
def unregister_from_activity(activity_name: str, email: str):
    """Unregister a student from an activity"""
    if activity_name not in activities:
        raise HTTPException(status_code=404, detail="活動が見つかりません")

    activity = activities[activity_name]

    if email not in activity["participants"]:
        raise HTTPException(status_code=400, detail="この学生はこの活動に登録されていません")

    activity["participants"].remove(email)
    return {"message": f"{email} さんを {activity_name} から登録解除しました"}
