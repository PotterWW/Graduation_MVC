import json
from datetime import datetime

class GraduationResult:
    @staticmethod
    def save(student_id, result):
        try:
            with open("data/graduation_results.json", encoding="utf-8") as f:
                data = json.load(f)
        except FileNotFoundError:
            data = []

        data.append({
            "student_id": student_id,
            "result": result,
            "date": datetime.now().isoformat()
        })

        with open("data/graduation_results.json", "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
