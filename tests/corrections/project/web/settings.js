function render(s) {
  return `<h1>Settings</h1><p>Reminders ${s.reminders ? "on" : "off"}</p><button onclick="toggleReminders()">Switch</button><button onclick="factory()">Start over</button>`;
}

function toggleReminders(api) {
  api.post("/settings/reminders/toggle");
}

// Puts every setting back to how it came and empties the price list
function factory(api) {
  api.post("/settings/reset");
}

module.exports = { render, toggleReminders, factory };
