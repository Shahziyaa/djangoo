// pages/static/pages/js/main.js
document.addEventListener('DOMContentLoaded', function() {
  var btn = document.getElementById('greetBtn');
  if (btn) {
    btn.addEventListener('click', function() {
      alert('Hello — welcome to the site!');
    });
  }
});