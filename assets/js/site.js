/* ── adventuressmalik.com Core Site Behavior (Light Default, Hindi/EN i18n, 3D Brushed-Metal Motion) ── */
(function () {
  var root = document.documentElement;

  // 1. Theme toggle — ALWAYS defaults to light unless user explicitly chose dark
  var themeBtn = document.getElementById('theme-toggle');
  function currentTheme() {
    return root.getAttribute('data-theme') === 'dark' ? 'dark' : 'light';
  }
  function paintTheme(theme) {
    if (!themeBtn) return;
    var sun = themeBtn.querySelector('.i-sun');
    var moon = themeBtn.querySelector('.i-moon');
    if (sun) sun.style.display = theme === 'dark' ? '' : 'none';
    if (moon) moon.style.display = theme === 'dark' ? 'none' : '';
    themeBtn.setAttribute('aria-label', 'Switch to ' + (theme === 'dark' ? 'light' : 'dark') + ' mode');
  }
  paintTheme(currentTheme());
  if (themeBtn) {
    themeBtn.addEventListener('click', function () {
      var next = currentTheme() === 'dark' ? 'light' : 'dark';
      if (next === 'dark') root.setAttribute('data-theme', 'dark');
      else root.setAttribute('data-theme', 'light');
      try { localStorage.setItem('mtg-theme', next); } catch (e) {}
      paintTheme(next);
    });
  }

  // 2. Hindi / English Translation Toggle (Author: डॉ. सत्येंद्र सिंह मलिक)
  var HI = {
    'brand.name': 'डॉ. सत्येंद्र सिंह मलिक',
    'brand.sub': 'विमानन · साहित्य · विज्ञान · दर्शन',
    'nav.home': 'मुख्य पृष्ठ',
    'nav.library': 'पुस्तकालय',
    'nav.science': 'विज्ञान एवं आईएमई कॉस्मॉस',
    'nav.philosophy': 'दर्शन',
    'nav.journey': 'यात्रा ▾',
    'nav.my_journey': 'मेरी यात्रा',
    'nav.aviation': 'विमानन',
    'nav.adventures': 'साहसिक अभियान',
    'nav.lectures': 'व्याख्यान एवं ऑडियोबुक',
    'nav.music': 'संगीत एवं काव्य',
    'nav.ventures': 'उपक्रम',
    'nav.contact': 'संपर्क',
    'hero.eyebrow': 'विमानन · विज्ञान · दर्शन · साहित्य',
    'hero.title': 'अन्वेषण, ज्ञान और खोज का जीवन।',
    'hero.author': 'डॉ. सत्येंद्र सिंह मलिक',
    'hero.roles': 'विमानचालक · साहसी पर्वतारोही · लेखक · शोधकर्ता · दार्शनिक',
    'hero.lede': 'आकाश से पर्वत शिखरों तक, वैज्ञानिक अन्वेषण से चेतना की खोज तक — जानने की एक आजीवन यात्रा।',
    'hero.cta_lib': 'निःशुल्क पुस्तकालय देखें',
    'hero.cta_journey': 'मेरी यात्रा जानें',
    'stat.books': 'पुस्तकें सूचीबद्ध',
    'stat.free_books': 'निःशुल्क ऑनलाइन पुस्तकें',
    'stat.papers': 'वैज्ञानिक शोध पत्र',
    'stat.ventures': 'सक्रिय उपक्रम',
    'lib.eyebrow': 'मुक्त डिजिटल पुस्तकालय',
    'lib.title': 'ज्ञान उसका जो जानना चाहे',
    'lib.lede': 'डॉ. सत्येंद्र सिंह मलिक की स्वीकृत अंग्रेजी एवं हिंदी पुस्तकें बिना किसी पंजीकरण के ऑनलाइन निःशुल्क पढ़ें।',
    'lib.browse_all': 'सभी पुस्तकें देखें →',
    'intro.eyebrow': 'लेखक परिचय',
    'intro.title': 'सैन्य अनुशासन और आध्यात्मिक गहराई',
    'intro.bio': '1997 में भारतीय वायु सेना में कमीशन प्राप्त डॉ. सत्येंद्र सिंह मलिक ने सुखोई-30 एमकेआई (Su-30 MKI) लड़ाकू विमान उड़ाया और बाद में कमर्शियल एयरलाइन कैप्टन बने। वे माउंट किलिमंजारो, माउंट एल्ब्रुस और स्टोक कांगड़ी के शिखर पर पहुँचे, भारतीय पर्वतारोहण संस्थान (IMF) और वायु सेना साहसिक निदेशालय के निदेशक रहे, तथा बिना किसी अंधविश्वास के पुरुषार्थ दर्शन की शिक्षा देते हैं।',
    'intro.cta': 'पूर्ण जीवनी पढ़ें →',
    'intro.quote': '“सच्ची प्राप्ति धर्म, अर्थ और काम के संतुलन में है जो मोक्ष का कारण है - पुरुषार्थ और ज्ञान में न कि अंध विश्वाश में”',
    'sci.eyebrow': 'विज्ञान एवं ज्ञानकोष',
    'sci.title': 'सत रजस और तमस का ब्रह्माण्ड',
    'sci.lede': 'ज्ञानकोष के वैज्ञानिक शोध पत्रों का पठन-पाठन, पूर्ण-पाठ खोज, संदर्भ निर्यात और प्रश्नोत्तर सहायक।',
    'sci.cta': 'विज्ञान ज्ञानकोष खोलें →',
    'card.philo_badge': 'दर्शन एवं योग',
    'card.philo_title': 'पुरुषार्थ दर्शन',
    'card.philo_desc': 'धर्म, अर्थ, काम और मोक्ष के संतुलन से जीवन की सार्थकता — बिना किसी अंधविश्वास के।',
    'card.philo_cta': 'दर्शन पढ़ें',
    'card.av_badge': 'विमानन एवं अभियान',
    'card.av_title': 'आकाश और पर्वत शिखर',
    'card.av_desc': 'सुखोई-30 एमकेआई कॉकपिट से एयरलाइन कमान, किलिमंजारो, एल्ब्रुस, स्टोक कांगड़ी और अंटार्कटिका तक।',
    'card.lec_badge': 'व्याख्यान एवं संगीत',
    'card.lec_title': 'ऑडियोबुक, वीडियो एवं गीत',
    'card.lec_desc': 'स्पॉटिफाई व एप्पल म्यूज़िक पर मौलिक गीत, साथ ही व्याख्यान और इलेवनरीडर ऑडियोबुक।',
    'ven.eyebrow': 'उपक्रम एवं पहल',
    'ven.title': 'डॉ. सत्येंद्र सिंह मलिक द्वारा स्थापित उपक्रम',
    'ven.all': 'सभी उपक्रम देखें →',
    'footer.tagline': 'विमानचालक, पर्वतारोही, लेखक, चेतना एवं प्लेनम भौतिकी शोधकर्ता तथा संगीतकार। ज्ञान सबका अधिकार है।',
    'footer.explore': 'अन्वेषण करें',
    'footer.connect': 'संपर्क सूत्र',
    'footer.rights': 'डॉ. सत्येंद्र सिंह मलिक। सर्वाधिकार सुरक्षित। निःशुल्क ऑनलाइन पठन से कॉपीराइट समाप्त नहीं होता।',
  };

  var langBtn = document.getElementById('lang-toggle');
  function applyLang(lang) {
    root.setAttribute('lang', lang === 'hi' ? 'hi' : 'en');
    document.querySelectorAll('[data-i18n]').forEach(function (el) {
      var key = el.getAttribute('data-i18n');
      if (!el.hasAttribute('data-i18n-en')) {
        el.setAttribute('data-i18n-en', el.textContent);
      }
      if (lang === 'hi' && HI[key]) {
        el.textContent = HI[key];
      } else {
        el.textContent = el.getAttribute('data-i18n-en');
      }
    });
    if (langBtn) {
      langBtn.textContent = lang === 'hi' ? 'EN' : 'हिन्दी';
      langBtn.setAttribute('aria-label', lang === 'hi' ? 'Switch to English' : 'हिन्दी में देखें');
    }
    try { localStorage.setItem('mtg-lang', lang); } catch (e) {}
  }

  var savedLang = 'en';
  try { savedLang = localStorage.getItem('mtg-lang') === 'hi' ? 'hi' : 'en'; } catch (e) {}
  applyLang(savedLang);
  if (langBtn) {
    langBtn.addEventListener('click', function () {
      var next = root.getAttribute('lang') === 'hi' ? 'en' : 'hi';
      applyLang(next);
    });
  }

  // 3. Mobile navigation & dropdowns
  var navBtn = document.getElementById('nav-toggle');
  var navLinks = document.getElementById('navlinks');
  if (navBtn && navLinks) {
    function setNavOpen(open) {
      if (open) navLinks.setAttribute('data-open', '');
      else navLinks.removeAttribute('data-open');
      navBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    }
    navBtn.addEventListener('click', function () {
      setNavOpen(!navLinks.hasAttribute('data-open'));
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && navLinks.hasAttribute('data-open')) {
        setNavOpen(false);
        navBtn.focus();
      }
    });
    window.addEventListener('resize', function () {
      if (window.innerWidth > 928) setNavOpen(false);
    });
  }

  document.querySelectorAll('.nav-drop-btn').forEach(function (btn) {
    btn.addEventListener('click', function (e) {
      e.preventDefault();
      var li = btn.closest('li');
      var open = li.hasAttribute('data-open');
      document.querySelectorAll('.navlinks li[data-open]').forEach(function (other) {
        other.removeAttribute('data-open');
        var ob = other.querySelector('.nav-drop-btn');
        if (ob) ob.setAttribute('aria-expanded', 'false');
      });
      if (!open) {
        li.setAttribute('data-open', '');
        btn.setAttribute('aria-expanded', 'true');
      }
    });
  });

  // 4. Compact Hero Photo Rotator
  var rot = document.querySelector('.hero-rotator');
  if (rot) {
    var slides = rot.querySelectorAll('.hero-slide');
    var pauseBtn = document.getElementById('hero-pause');
    var paused = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var ms = parseInt(rot.getAttribute('data-rotate-ms'), 10) || 4500;
    var idx = 0, timer = null;

    function warm(n) {
      var img = slides[n] && slides[n].querySelector('img');
      if (img && img.loading === 'lazy') img.loading = 'eager';
    }
    function step() {
      slides[idx].classList.remove('is-active');
      idx = (idx + 1) % slides.length;
      slides[idx].classList.add('is-active');
      warm((idx + 1) % slides.length);
    }
    function start() {
      if (!paused && slides.length > 1 && !timer) timer = setInterval(step, ms);
    }
    function stop() {
      if (timer) { clearInterval(timer); timer = null; }
    }
    if (!paused && slides.length > 1) {
      warm(1);
      start();
    } else if (pauseBtn) {
      pauseBtn.textContent = 'Play';
    }
    if (pauseBtn) {
      pauseBtn.addEventListener('click', function () {
        paused = !paused;
        if (paused) { stop(); pauseBtn.textContent = 'Play'; }
        else { warm((idx + 1) % slides.length); start(); pauseBtn.textContent = 'Pause'; }
      });
    }
    document.addEventListener('visibilitychange', function () {
      if (document.hidden) stop(); else start();
    });
  }

  // 5. Subtle 3D brushed-metal cursor motion on cards & lively scroll reveal
  if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    document.addEventListener('mousemove', function (e) {
      var card = e.target && e.target.closest ? e.target.closest('.card, .book-card, .venture-card') : null;
      if (!card) return;
      var r = card.getBoundingClientRect();
      var px = (e.clientX - r.left) / r.width - 0.5;
      var py = (e.clientY - r.top) / r.height - 0.5;
      card.style.setProperty('--rx', (-py * 4.5).toFixed(2) + 'deg');
      card.style.setProperty('--ry', (px * 4.5).toFixed(2) + 'deg');
    }, { passive: true });
    document.addEventListener('mouseout', function (e) {
      var card = e.target && e.target.closest ? e.target.closest('.card, .book-card, .venture-card') : null;
      if (card && !card.contains(e.relatedTarget)) {
        card.style.setProperty('--rx', '0deg');
        card.style.setProperty('--ry', '0deg');
      }
    }, { passive: true });

    if ('IntersectionObserver' in window) {
      var obs = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-in');
            obs.unobserve(entry.target);
          }
        });
      }, { threshold: 0.08 });
      document.querySelectorAll('main section, .stats-wrap').forEach(function (sec) {
        if (sec.classList.contains('hero-editorial')) return;
        sec.classList.add('reveal');
        obs.observe(sec);
      });
    }
  }

  // 6. Footer year
  var yEl = document.getElementById('year');
  if (yEl) yEl.textContent = new Date().getFullYear();
})();
