const taskForm = document.getElementById("task-form");
const taskTitleInput = document.getElementById("task-title");
const taskCategorySelect = document.getElementById("task-category");
const taskList = document.getElementById("task-list");
const taskCount = document.getElementById("task-count");

// 1. READ: Fetch all tasks from Flask backend (GET /api/tasks)
async function fetchTasks() {
    try {
        const response = await fetch("/api/tasks");
        const tasks = await response.json();
        renderTasks(tasks);
    } catch (error) {
        console.error("Error fetching tasks:", error);
    }
}

// 2. Render tasks into the DOM
function renderTasks(tasks) {
    taskList.innerHTML = "";
    taskCount.textContent = `${tasks.length} items`;

    if (tasks.length === 0) {
        taskList.innerHTML = `<li style="text-align: center; color: #94a3b8; padding: 12px;">No active tasks found.</li>`;
        return;
    }

    tasks.forEach(task => {
        const li = document.createElement("li");
        li.className = `task-item ${task.status === "Completed" ? "completed" : ""}`;
        
        li.innerHTML = `
            <div class="task-info">
                <span class="badge">${task.category}</span>
                <span class="task-title">${task.title}</span>
            </div>
            <div class="task-actions">
                <button class="btn-toggle" onclick="toggleTask(${task.id})">
                    ${task.status === "Completed" ? "Undo" : "Done"}
                </button>
                <button class="btn-delete" onclick="deleteTask(${task.id})">Delete</button>
            </div>
        `;
        taskList.appendChild(li);
    });
}

// 3. CREATE: Add new task (POST /api/tasks)
taskForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const title = taskTitleInput.value.trim();
    const category = taskCategorySelect.value;

    if (!title) return;

    await fetch("/api/tasks", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ title, category })
    });

    taskTitleInput.value = "";
    fetchTasks();
});

// 4. UPDATE: Toggle task status (PATCH /api/tasks/<id>)
async function toggleTask(id) {
    await fetch(`/api/tasks/${id}`, { method: "PATCH" });
    fetchTasks();
}

// 5. DELETE: Remove task (DELETE /api/tasks/<id>)
async function deleteTask(id) {
    await fetch(`/api/tasks/${id}`, { method: "DELETE" });
    fetchTasks();
}

// Initial fetch on page load
fetchTasks();