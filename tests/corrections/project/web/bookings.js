function render(bookings) {
  const rows = bookings.map(b =>
    `<tr><td>${b.patient}</td><td>${b.treatment}</td><td>${b.date}</td><td><button onclick="cancelBooking('${b.id}')">Cancel</button></td></tr>`);
  return `<h1>Bookings</h1><table>${rows.join("")}</table>`;
}

function cancelBooking(id, api) {
  api.post(`/bookings/${id}/cancel`);
}

module.exports = { render, cancelBooking };
