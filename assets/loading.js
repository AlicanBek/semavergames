// The loading screen stays for three seconds, then fades away. Without this script it never shows (see the noscript rule).
(function () {
  var screen = document.querySelector('.loading');
  if (!screen) return;
  document.documentElement.classList.add('is-loading');
  setTimeout(function () {
    screen.classList.add('is-leaving');
    document.documentElement.classList.remove('is-loading');
    setTimeout(function () { screen.remove(); }, 320);
  }, 3000);
})();
