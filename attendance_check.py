from flask import Flask, request, jsonify
from database import get_collection

app = Flask(__name__)

collection = get_collection("student_attendance", "students")

@app.route('/check_attendance', methods=['POST'])
def check_attendance():
    rollno = request.form['rollno']
    student = collection.find_one({"rollno": rollno})
    if student:
        return jsonify({"message": f"Attendance found for {student['name']}."})
    else:
        return jsonify({"message": "No attendance record found."})

if __name__ == '__main__':
    app.run(debug=True, port=5001)
