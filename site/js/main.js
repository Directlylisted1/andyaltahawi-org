/* Meridian Noir interactions: mobile nav, scroll reveals, tagline word
 * reveal, contact mailto. All motion respects prefers-reduced-motion. */
(function () {
	'use strict';

	var reduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

	/* Mobile nav toggle */
	var toggle = document.querySelector('.nav-toggle');
	if (toggle) {
		toggle.addEventListener('click', function () {
			var open = document.body.classList.toggle('nav-open');
			toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
			document.body.style.overflow = open ? 'hidden' : '';
		});
		document.querySelectorAll('.mobile-menu a').forEach(function (a) {
			a.addEventListener('click', function () {
				document.body.classList.remove('nav-open');
				document.body.style.overflow = '';
			});
		});
	}

	/* Scroll reveals */
	var revealEls = document.querySelectorAll('.reveal');
	if (reduced || !('IntersectionObserver' in window)) {
		revealEls.forEach(function (el) { el.classList.add('in'); });
	} else {
		var io = new IntersectionObserver(function (entries) {
			entries.forEach(function (e) {
				if (e.isIntersecting) {
					e.target.classList.add('in');
					io.unobserve(e.target);
				}
			});
		}, { rootMargin: '0px 0px -40px 0px' });
		revealEls.forEach(function (el) { io.observe(el); });
	}

	/* Tagline: words activate one at a time in reading order */
	var tag = document.querySelector('.tagline p');
	if (tag) {
		var words = tag.textContent.trim().split(/\s+/);
		tag.innerHTML = words.map(function (w) { return '<span class="w">' + w + '</span>'; }).join(' ');
		var spans = tag.querySelectorAll('.w');
		if (reduced || !('IntersectionObserver' in window)) {
			spans.forEach(function (s) { s.classList.add('on'); });
		} else {
			var lit = 0;
			var tio = new IntersectionObserver(function (entries) {
				entries.forEach(function (e) {
					if (!e.isIntersecting) return;
					tio.unobserve(e.target);
					var idx = Array.prototype.indexOf.call(spans, e.target);
					for (var i = lit; i <= idx; i++) {
						(function (s, d) { setTimeout(function () { s.classList.add('on'); }, d); })(spans[i], (i - lit) * 60);
					}
					lit = Math.max(lit, idx + 1);
				});
			}, { rootMargin: '0px 0px -25% 0px' });
			spans.forEach(function (s) { tio.observe(s); });
		}
	}

	/* Contact form: opens the visitor's own email app addressed to
	 * info@directlylisted.com. Nothing is posted or stored on this site. */
	var form = document.getElementById('contact-form');
	if (form) {
		form.addEventListener('submit', function (e) {
			e.preventDefault();
			if (form.elements.website && form.elements.website.value) { return; }
			var v = function (name) { var el = form.elements[name]; return el && el.value ? el.value.trim() : ''; };
			var name = (v('first') + ' ' + v('last')).trim();
			var subject = 'Website inquiry from ' + (name || 'the contact form');
			var body = 'Name: ' + name + '\nEmail: ' + v('email') + '\nPhone / WhatsApp: ' + v('phone') + '\n\n' + v('message');
			window.location.href = 'mailto:info@directlylisted.com?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
			var note = form.querySelector('.form-note');
			if (note) { note.textContent = 'Your email app should now be open with the message ready to send to info@directlylisted.com. If it did not open, email us directly at info@directlylisted.com.'; }
		});
	}
})();
