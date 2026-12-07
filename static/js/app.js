const form = document.getElementById("searchForm");
const input = document.getElementById("trainNumber");
const button = document.getElementById("searchButton");
const error = document.getElementById("error");
const results = document.getElementById("results");

function escapeHtml(value) {
  return String(value ?? "").replace(/[&<>"']/g, char =>
    ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#039;" })[char]
  );
}

form.addEventListener("submit", async event => {
  event.preventDefault();
  const trainNumber = input.value.trim();
  if (!/^\d+$/.test(trainNumber)) {
    error.textContent = "Please enter a valid numeric train number.";
    error.style.display = "block";
    return;
  }

  button.disabled = true;
  button.textContent = "Searching...";
  error.style.display = "none";
  results.style.display = "none";

  try {
    const response = await fetch(`/api/train/${encodeURIComponent(trainNumber)}`);
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Unable to find this train.");

    document.getElementById("trainName").textContent =
      `${data.train_name} (${data.train_number})`;
    document.getElementById("source").textContent = data.source;
    document.getElementById("destination").textContent = data.destination;
    document.getElementById("stationCount").textContent = `${data.route.length} stations`;

    document.getElementById("stations").innerHTML = data.route.map((station, index) => `
      <article class="station">
        <div class="node">${escapeHtml(station.serialNo || index + 1)}</div>
        <div>
          <div class="station-name">${escapeHtml(station.stationName)}</div>
          <span class="station-code">${escapeHtml(station.stationCode || "-")}</span>
        </div>
        <div class="time">
          <b>${escapeHtml(station.arrivalTime || "--")}</b><span>Arrival</span>
        </div>
        <div class="time">
          <b>${escapeHtml(station.departureTime || "--")}</b><span>Departure</span>
        </div>
        <div class="distance">
          <b>${escapeHtml(station.distance || "0")} km</b><span>Distance</span>
        </div>
      </article>
    `).join("");
    results.style.display = "block";
    results.scrollIntoView({ behavior: "smooth", block: "start" });
  } catch (err) {
    error.textContent = err.message;
    error.style.display = "block";
  } finally {
    button.disabled = false;
    button.textContent = "Find train";
  }
});
