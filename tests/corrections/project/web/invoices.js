function render(invoices) {
  const rows = invoices.map(i => {
    const due = new Date(i.due + "T00:00:00").toLocaleDateString("en-US");
    return `<li>${i.number} due ${due} <button onclick="voidInvoice('${i.number}')">Void</button></li>`;
  });
  return `<h1>Invoices</h1><ul>${rows.join("")}</ul>`;
}

function voidInvoice(number, api) {
  api.post(`/invoices/${number}/void`);
}

function markPaid(number, api) {
  api.post(`/invoices/${number}/paid`);
}

module.exports = { render, voidInvoice, markPaid };
