/* TaskFlow — lógica do painel Kanban (vanilla JS, sem dependências externas) */

const STATUS_COLUMNS = Array.from(
  document.getElementById("task-status").options
).map((o) => o.value);

const board = document.getElementById("board");
const modalBackdrop = document.getElementById("modal-backdrop");
const form = document.getElementById("task-form");
const btnDelete = document.getElementById("btn-delete");

let tasksCache = [];

// ---------------------------------------------------------------------
// Renderização
// ---------------------------------------------------------------------

function renderBoard() {
  board.innerHTML = "";

  STATUS_COLUMNS.forEach((status) => {
    const columnTasks = tasksCache.filter((t) => t.status === status);

    const column = document.createElement("section");
    column.className = "column";
    column.dataset.status = status;

    column.innerHTML = `
      <div class="column-header">
        <span>${status}</span>
        <span class="column-count">${columnTasks.length}</span>
      </div>
    `;

    if (columnTasks.length === 0) {
      const hint = document.createElement("p");
      hint.className = "empty-hint";
      hint.textContent = "Nenhuma tarefa nesta coluna";
      column.appendChild(hint);
    }

    columnTasks.forEach((task) => column.appendChild(renderCard(task)));

    column.addEventListener("dragover", (e) => {
      e.preventDefault();
      column.classList.add("drag-over");
    });
    column.addEventListener("dragleave", () => column.classList.remove("drag-over"));
    column.addEventListener("drop", async (e) => {
      e.preventDefault();
      column.classList.remove("drag-over");
      const taskId = e.dataTransfer.getData("text/task-id");
      if (taskId) await updateTask(taskId, { status });
    });

    board.appendChild(column);
  });

  updateStats();
}

function renderCard(task) {
  const card = document.createElement("article");
  card.className = "card";
  card.draggable = true;
  card.dataset.priority = task.priority;
  card.innerHTML = `
    <div class="card-title">${escapeHtml(task.title)}</div>
    <div class="card-meta">
      <span class="priority-tag">${task.priority}</span>
      <span>${task.assigned_to ? escapeHtml(task.assigned_to) : "—"}</span>
    </div>
  `;

  card.addEventListener("dragstart", (e) => {
    e.dataTransfer.setData("text/task-id", task.id);
  });
  card.addEventListener("click", () => openModal(task));

  return card;
}

function updateStats() {
  document.getElementById("stat-total").textContent = tasksCache.length;
  document.getElementById("stat-critical").textContent = tasksCache.filter(
    (t) => t.priority === "Crítica"
  ).length;
  document.getElementById("stat-done").textContent = tasksCache.filter(
    (t) => t.status === "Concluído"
  ).length;
}

function escapeHtml(str) {
  const div = document.createElement("div");
  div.textContent = str;
  return div.innerHTML;
}

// ---------------------------------------------------------------------
// Chamadas à API
// ---------------------------------------------------------------------

async function fetchTasks() {
  const res = await fetch("/api/tasks");
  tasksCache = await res.json();
  renderBoard();
}

async function createTask(payload) {
  const res = await fetch("/api/tasks", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  if (!res.ok) throw new Error((await res.json()).error);
  await fetchTasks();
}

async function updateTask(id, payload) {
  const res = await fetch(`/api/tasks/${id}`, {
    method: "PATCH",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  if (!res.ok) throw new Error((await res.json()).error);
  await fetchTasks();
}

async function deleteTask(id) {
  const res = await fetch(`/api/tasks/${id}`, { method: "DELETE" });
  if (!res.ok) throw new Error((await res.json()).error);
  await fetchTasks();
}

// ---------------------------------------------------------------------
// Modal
// ---------------------------------------------------------------------

function openModal(task = null) {
  document.getElementById("modal-title").textContent = task ? "Editar tarefa" : "Nova tarefa";
  document.getElementById("task-id").value = task ? task.id : "";
  document.getElementById("task-title").value = task ? task.title : "";
  document.getElementById("task-description").value = task ? task.description || "" : "";
  document.getElementById("task-priority").value = task ? task.priority : "Média";
  document.getElementById("task-status").value = task ? task.status : STATUS_COLUMNS[0];
  document.getElementById("task-assigned").value = task ? task.assigned_to || "" : "";
  btnDelete.hidden = !task;
  modalBackdrop.classList.add("open");
}

function closeModal() {
  modalBackdrop.classList.remove("open");
  form.reset();
}

document.getElementById("btn-open-new").addEventListener("click", () => openModal());
document.getElementById("btn-cancel").addEventListener("click", closeModal);
modalBackdrop.addEventListener("click", (e) => {
  if (e.target === modalBackdrop) closeModal();
});

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  const id = document.getElementById("task-id").value;
  const payload = {
    title: document.getElementById("task-title").value,
    description: document.getElementById("task-description").value,
    priority: document.getElementById("task-priority").value,
    status: document.getElementById("task-status").value,
    assigned_to: document.getElementById("task-assigned").value,
  };
  try {
    if (id) await updateTask(id, payload);
    else await createTask(payload);
    closeModal();
  } catch (err) {
    alert(err.message);
  }
});

btnDelete.addEventListener("click", async () => {
  const id = document.getElementById("task-id").value;
  if (!id) return;
  if (!confirm("Excluir esta tarefa?")) return;
  try {
    await deleteTask(id);
    closeModal();
  } catch (err) {
    alert(err.message);
  }
});

// ---------------------------------------------------------------------
fetchTasks();
