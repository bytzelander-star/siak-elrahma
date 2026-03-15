// ── SIAK El Rahma — main.js ────────────────────────────────────

// Sidebar toggle
const sidebar       = document.getElementById('sidebar');
const sidebarToggle = document.getElementById('sidebarToggle');
const overlay       = document.getElementById('sidebarOverlay');

if (sidebarToggle) {
  sidebarToggle.addEventListener('click', () => {
    sidebar.classList.toggle('open');
    overlay.classList.toggle('show');
  });
}
if (overlay) {
  overlay.addEventListener('click', () => {
    sidebar.classList.remove('open');
    overlay.classList.remove('show');
  });
}

// Collapsible nav groups
document.querySelectorAll('.nav-group-toggle').forEach(toggle => {
  toggle.addEventListener('click', () => {
    const group = toggle.closest('.nav-group');
    group.classList.toggle('open');
  });
});

// Current date display
const dateEl = document.getElementById('currentDate');
if (dateEl) {
  const opts = { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' };
  dateEl.textContent = new Date().toLocaleDateString('id-ID', opts);
}

// ── Counter animation ──────────────────────────────────────────
function animateCounter(el) {
  const target = parseInt(el.dataset.target, 10);
  const dur    = 1000;
  const step   = 30;
  const inc    = target / (dur / step);
  let   cur    = 0;
  const timer  = setInterval(() => {
    cur += inc;
    if (cur >= target) { cur = target; clearInterval(timer); }
    el.textContent = Math.floor(cur);
  }, step);
}

const counterEls = document.querySelectorAll('.stat-value[data-target]');
if (counterEls.length) {
  const io = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (e.isIntersecting) {
        animateCounter(e.target);
        io.unobserve(e.target);
      }
    });
  });
  counterEls.forEach(el => io.observe(el));
}

// ── Auto-dismiss flash messages ────────────────────────────────
document.querySelectorAll('.flash-msg').forEach(msg => {
  setTimeout(() => {
    msg.style.opacity = '0';
    msg.style.transform = 'translateY(-8px)';
    msg.style.transition = 'all .4s ease';
    setTimeout(() => msg.remove(), 400);
  }, 4000);
});

// ── Table row fade-in ──────────────────────────────────────────
document.querySelectorAll('.data-table tbody tr').forEach((row, i) => {
  row.style.opacity = '0';
  row.style.transform = 'translateY(6px)';
  row.style.transition = `opacity .3s ease ${i * 0.04}s, transform .3s ease ${i * 0.04}s`;
  setTimeout(() => {
    row.style.opacity   = '1';
    row.style.transform = 'translateY(0)';
  }, 50);
});

// ── Confirm delete ─────────────────────────────────────────────
document.querySelectorAll('.btn-delete').forEach(btn => {
  btn.addEventListener('click', e => {
    if (!confirm('Yakin ingin menghapus data ini?')) e.preventDefault();
  });
});

// ── Simple search filter for tables ───────────────────────────
const searchInput = document.getElementById('tableSearch');
if (searchInput) {
  searchInput.addEventListener('input', () => {
    const q = searchInput.value.toLowerCase();
    document.querySelectorAll('.data-table tbody tr').forEach(row => {
      row.style.display = row.textContent.toLowerCase().includes(q) ? '' : 'none';
    });
  });
}
