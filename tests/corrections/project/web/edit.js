function render(b) {
  return `<h1>Change booking</h1><form><input name="treatment" value="${b.treatment}"><input type="date" name="date" value="${b.date}"><button>Save</button></form>`;
}

function save(b, api) {
  api.post(`/bookings/${b.id}`, { treatment: b.treatment, date: b.date });
}

module.exports = { render, save };
