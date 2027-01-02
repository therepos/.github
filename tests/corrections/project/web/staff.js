const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];

function render(staff) {
  const rows = staff.map(s => {
    const t = new Date(s.lastSeen + "T00:00:00");
    return `<li>${s.name}, last signed in ${MONTHS[t.getMonth()]} ${t.getDate()} <button onclick="dropAccess('${s.id}')">Remove</button></li>`;
  });
  return `<h1>Staff</h1><ul>${rows.join("")}</ul>`;
}

function dropAccess(id, api) {
  api.post(`/staff/${id}/remove`);
}

module.exports = { render, dropAccess };
