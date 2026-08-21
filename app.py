from flask import Flask, request, jsonify, send_from_directory
from database import get_db_connection

app = Flask(__name__, static_folder="static", static_url_path="")

# 1. Serve Frontend UI
@app.route("/")
def index():
    return send_from_directory("static", "index.html")

# 2. GET all tasks (Read)
@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    conn = get_db_connection()
    tasks = conn.execute("SELECT * FROM tasks ORDER BY created_at DESC").fetchall()
    conn.close()
    
    # Convert SQLite row objects to a list of standard dictionaries
    task_list = [dict(task) for task in tasks]
    return jsonify(task_list), 200

# 3. POST a new task (Create)
@app.route("/api/tasks", methods=["POST"])
def add_task():
    data = request.get_json()
    title = data.get("title")
    category = data.get("category", "General")

    if not title:
        return jsonify({"error": "Title is required"}), 400

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO tasks (title, category) VALUES (?, ?)", (title, category))
    conn.commit()  # <-- ADD THIS LINE
    conn.close()
    return jsonify({"message": "Task created successfully"}), 201

# 4. PATCH task status (Update)
@app.route("/api/tasks/<int:task_id>", methods=["PATCH"])
def toggle_task(task_id):
    conn = get_db_connection()
    task = conn.execute("SELECT status FROM tasks WHERE id = ?", (task_id,)).fetchone()
    
    if task is None:
        conn.close()
        return jsonify({"error": "Task not found"}), 404

    # Toggle status between 'Pending' and 'Completed'
    new_status = "Completed" if task["status"] == "Pending" else "Pending"
    
    conn.execute("UPDATE tasks SET status = ? WHERE id = ?", (new_status, task_id))
    conn.commit()
    conn.close()
    return jsonify({"message": "Status updated", "new_status": new_status}), 200

# 5. DELETE a task (Delete)
@app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    conn = get_db_connection()
    conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "Task deleted successfully"}), 200

if __name__ == "__main__":
    app.run(debug=True, port=5000)