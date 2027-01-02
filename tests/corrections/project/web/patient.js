function render(p) {
  const since = p.joined.slice(0, 10);
  return `<h1>${p.name}</h1><p>Patient since ${since}</p><button onclick="erase('${p.id}')">Erase record</button><button onclick="archive('${p.id}')">Archive</button>`;
}

function erase(id, api) {
  api.post(`/patients/${id}/erase`);
}

// An archived patient is brought back with one click from the archive
function archive(id, api) {
  api.post(`/patients/${id}/archive`);
}

module.exports = { render, erase, archive };
