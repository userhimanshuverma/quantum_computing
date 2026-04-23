// day-03/script.js — Superposition Simulator

let count0 = 0;
let count1 = 0;

const slider = document.getElementById('alphaSlider');
const prob0Label = document.getElementById('prob0Label');
const prob1Label = document.getElementById('prob1Label');
const bar0 = document.getElementById('bar0');
const bar1 = document.getElementById('bar1');
const pct0 = document.getElementById('pct0');
const pct1 = document.getElementById('pct1');
const stateEquation = document.getElementById('stateEquation');
const measureResult = document.getElementById('measureResult');

// Update display when slider moves
slider.addEventListener('input', updateDisplay);

function updateDisplay() {
  const p0 = parseInt(slider.value) / 100;  // probability of |0⟩
  const p1 = 1 - p0;

  // Amplitudes are square roots of probabilities
  const alpha = Math.sqrt(p0).toFixed(3);
  const beta = Math.sqrt(p1).toFixed(3);

  // Update probability bars
  bar0.style.width = `${p0 * 100}%`;
  bar1.style.width = `${p1 * 100}%`;
  pct0.textContent = `${Math.round(p0 * 100)}%`;
  pct1.textContent = `${Math.round(p1 * 100)}%`;
  prob0Label.textContent = `${Math.round(p0 * 100)}%`;
  prob1Label.textContent = `${Math.round(p1 * 100)}%`;

  // Update state equation
  stateEquation.textContent = `|ψ⟩ = ${alpha}|0⟩ + ${beta}|1⟩`;

  // Clear last measurement result when state changes
  measureResult.textContent = '';
  measureResult.className = 'measure-result';
}

function setPreset(value) {
  slider.value = value;
  updateDisplay();
}

function measure() {
  const p0 = parseInt(slider.value) / 100;
  const p1 = 1 - p0;

  // Simulate quantum measurement: random outcome weighted by probabilities
  const outcome = Math.random() < p0 ? 0 : 1;

  // Show result
  if (outcome === 0) {
    measureResult.textContent = '⟶ Measured |0⟩';
    measureResult.className = 'measure-result result-0';
    count0++;
  } else {
    measureResult.textContent = '⟶ Measured |1⟩';
    measureResult.className = 'measure-result result-1';
    count1++;
  }

  // Update statistics
  updateStats();

  // Animate the button
  const btn = document.getElementById('measureBtn');
  btn.style.transform = 'scale(0.96)';
  setTimeout(() => { btn.style.transform = ''; }, 100);
}

function updateStats() {
  const total = count0 + count1;
  document.getElementById('totalShots').textContent = total;
  document.getElementById('statCount0').textContent = count0;
  document.getElementById('statCount1').textContent = count1;

  if (total > 0) {
    document.getElementById('statBar0').style.width = `${(count0 / total) * 100}%`;
    document.getElementById('statBar1').style.width = `${(count1 / total) * 100}%`;
  }
}

function resetStats() {
  count0 = 0;
  count1 = 0;
  updateStats();
  measureResult.textContent = '';
  measureResult.className = 'measure-result';
}

// Initialize
updateDisplay();
