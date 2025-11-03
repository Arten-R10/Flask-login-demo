// Small JS utilities for UI
function togglePassword(fieldId) {
  const el = document.getElementById(fieldId);
  if (!el) return;
  if (el.type === 'password') {
    el.type = 'text';
  } else {
    el.type = 'password';
  }
}
// basic client-side form prevent double submit
document.addEventListener('submit', function(e){
  const btn = e.target.querySelector('button[type="submit"], button');
  if (btn) {
    btn.disabled = true;
    setTimeout(()=>btn.disabled=false, 1500);
  }
}, true);
