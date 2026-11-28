/**
 * Build Bright University (BBU) - Student Management System
 * Main JavaScript - Enhanced UI Interactions
 */

document.addEventListener('DOMContentLoaded', function () {

  // ── Auto-dismiss alerts after 5s ──
  document.querySelectorAll('.alert.alert-dismissible').forEach(function (alert) {
    setTimeout(function () {
      alert.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
      alert.style.opacity = '0';
      alert.style.transform = 'translateY(-10px)';
      setTimeout(() => alert.remove(), 650);
    }, 5000);
  });

  // ── Bootstrap Tooltips ──
  var tooltips = document.querySelectorAll('[data-bs-toggle="tooltip"]');
  tooltips.forEach(function (el) {
    new bootstrap.Tooltip(el, { trigger: 'hover' });
  });

  // ── Animate stat numbers ──
  document.querySelectorAll('.stat-number[data-count]').forEach(function (el) {
    var target = parseInt(el.getAttribute('data-count'), 10);
    var current = 0;
    var step = Math.ceil(target / 40);
    var timer = setInterval(function () {
      current += step;
      if (current >= target) { current = target; clearInterval(timer); }
      el.textContent = current.toLocaleString();
    }, 30);
  });

  // ── Active nav link highlight ──
  var currentPath = window.location.pathname;
  document.querySelectorAll('.navbar-nav .nav-link').forEach(function (link) {
    if (link.getAttribute('href') && currentPath.startsWith(link.getAttribute('href')) && link.getAttribute('href') !== '/') {
      link.classList.add('active');
    }
  });

  // ── Score bars animate on load ──
  document.querySelectorAll('.score-bar').forEach(function (bar) {
    var w = bar.getAttribute('data-width') || '0';
    bar.style.width = '0%';
    setTimeout(function () { bar.style.width = w + '%'; }, 200);
  });

  // ── Confirm delete ──
  document.querySelectorAll('[data-confirm]').forEach(function (el) {
    el.addEventListener('click', function (e) {
      if (!confirm(el.getAttribute('data-confirm'))) { e.preventDefault(); }
    });
  });

  // ── Password toggle ──
  document.querySelectorAll('.password-toggle').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var input = document.querySelector(btn.getAttribute('data-target'));
      if (!input) return;
      if (input.type === 'password') {
        input.type = 'text';
        btn.innerHTML = '<i class="fas fa-eye-slash"></i>';
      } else {
        input.type = 'password';
        btn.innerHTML = '<i class="fas fa-eye"></i>';
      }
    });
  });

  console.log('✅ BBU Student Management System - JS loaded.');
});

// ── Clipboard helper ──
function copyToClipboard(text, btn) {
  var orig = btn.innerHTML;
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(text).then(function () { showCopied(btn, orig); });
  } else {
    var tmp = document.createElement('input');
    tmp.value = text;
    document.body.appendChild(tmp);
    tmp.select();
    document.execCommand('copy');
    document.body.removeChild(tmp);
    showCopied(btn, orig);
  }
}

function showCopied(btn, orig) {
  btn.innerHTML = '<i class="fas fa-check text-success"></i>';
  setTimeout(function () {
    btn.innerHTML = orig;
  }, 1500);
}

// ── Login fill helper ──
function fillLogin(username, password) {
  var u = document.getElementById('id_username');
  var p = document.getElementById('id_password');
  if (u && p) { u.value = username; p.value = password; u.focus(); }
}
