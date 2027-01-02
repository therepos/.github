function render(day, slots) {
  const [y, m, d] = day.split("-");
  const items = slots.map(s => `<li>${s.time} ${s.patient}</li>`);
  return `<h1>${d}/${m}/${y}</h1><ul>${items.join("")}</ul><button onclick="clearDay('${day}')">Clear day</button>`;
}

function clearDay(day, api) {
  api.post(`/calendar/${day}/clear`);
}

module.exports = { render, clearDay };
