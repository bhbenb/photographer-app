/* B2 Visuals: header, menu, YouTube cards, contact email builder. No libraries. */
(function () {
  var nav = document.getElementById('nav');
  function solid() { if (nav) nav.classList.toggle('is-solid', window.scrollY > 60); }
  solid(); window.addEventListener('scroll', solid, { passive: true });

  var menuBtn = document.getElementById('menuBtn'), links = document.getElementById('navLinks');
  if (menuBtn && links) menuBtn.addEventListener('click', function () {
    var open = links.classList.toggle('open');
    menuBtn.setAttribute('aria-expanded', open); menuBtn.textContent = open ? 'Close' : 'Menu';
    if (open) nav.classList.add('is-solid'); else solid();
  });

  var subBtn = document.querySelector('.sub-btn'), hasSub = document.querySelector('.has-sub');
  if (subBtn && hasSub) {
    subBtn.addEventListener('click', function () {
      var open = hasSub.classList.toggle('open'); subBtn.setAttribute('aria-expanded', open);
    });
    document.addEventListener('click', function (e) {
      if (!hasSub.contains(e.target)) { hasSub.classList.remove('open'); subBtn.setAttribute('aria-expanded', 'false'); }
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { hasSub.classList.remove('open'); subBtn.setAttribute('aria-expanded', 'false'); }
    });
  }

  // YouTube: load the player only when someone presses play
  document.querySelectorAll('[data-yt]').forEach(function (b) {
    b.addEventListener('click', function () {
      var wrap = document.createElement('div'); wrap.className = 'yt-frame';
      var f = document.createElement('iframe');
      f.src = 'https://www.youtube-nocookie.com/embed/' + b.getAttribute('data-yt') + '?autoplay=1&rel=0';
      f.title = b.getAttribute('aria-label') || 'YouTube video';
      f.allow = 'accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture; fullscreen';
      f.allowFullscreen = true;
      wrap.appendChild(f);
      var old = b.parentNode.querySelector('.yt-frame'); if (old) old.remove();
      b.parentNode.insertBefore(wrap, b.parentNode.firstChild);
      wrap.scrollIntoView({ behavior: 'smooth', block: 'center' });
    });
  });

  // Contact form: builds an email in the visitor's own email app
  var form = document.getElementById('mailForm');
  if (form) form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (!form.reportValidity()) return;
    var v = function (n) { return (form.elements[n].value || '').trim(); };
    var subject = 'Enquiry: ' + v('service') + (v('company') ? ' – ' + v('company') : '');
    var body = 'Name: ' + v('name') + '\n' +
      (v('company') ? 'Company / artist: ' + v('company') + '\n' : '') +
      'Service: ' + v('service') + '\n' +
      (v('location') ? 'Location: ' + v('location') + '\n' : '') +
      (v('when') ? 'Dates / deadlines: ' + v('when') + '\n' : '') +
      '\n' + v('message') + '\n';
    window.location.href = 'mailto:' + form.getAttribute('data-to') +
      '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
  });
})();
