from flask import Flask, request, jsonify, render_template
from database import get_collection

app = Flask(__name__)

attendance_collection = get_collection("face_recognition_db", "attendance")

@app.route('/retrieve_attendance', methods=['GET', 'POST'])
def retrieve_attendance():
    if request.method == 'POST':
        date = request.form['date']
        print(f"Received date: {date}")  # Debugging statement
        records = attendance_collection.find({"date": date})
        attendance_list = [{"name": record["name"], "time": record["time"]} for record in records]
        print(f"Attendance records: {attendance_list}")  # Debugging statement
        return render_template('retrieve_attendance.html', attendance=attendance_list, date=date)
    return render_template('retrieve_attendance.html', attendance=[], date='')

if __name__ == '__main__':
    app.run(debug=True)
