(function () {
  'use strict';

  var root = document.documentElement;
  window.dataLayer = window.dataLayer || [];

  function pushEvent(eventName, params) {
    var payload = { event: eventName };
    if (params) {
      Object.keys(params).forEach(function (k) {
        if (params[k] !== undefined && params[k] !== null && params[k] !== '') {
          payload[k] = params[k];
        }
      });
    }
    window.dataLayer.push(payload);
  }

  /* 1. Light / Dark Ledger Theme Toggle */
  var themeToggle = document.getElementById('theme-toggle');
  var sunIcon = document.getElementById('icon-sun');
  var moonIcon = document.getElementById('icon-moon');

  function applyTheme(theme) {
    if (theme === 'dark') {
      root.setAttribute('data-theme', 'dark');
      if (sunIcon && moonIcon) {
        sunIcon.style.display = 'block';
        moonIcon.style.display = 'none';
      }
      if (themeToggle) {
        themeToggle.setAttribute('aria-label', 'Switch to light mode');
      }
    } else {
      root.removeAttribute('data-theme');
      if (sunIcon && moonIcon) {
        sunIcon.style.display = 'none';
        moonIcon.style.display = 'block';
      }
      if (themeToggle) {
        themeToggle.setAttribute('aria-label', 'Switch to dark mode');
      }
    }
  }

  var savedTheme = null;
  try {
    savedTheme = window.localStorage.getItem('ima-pms-theme');
  } catch (e) {
    savedTheme = null;
  }
  applyTheme(savedTheme === 'dark' ? 'dark' : 'light');

  if (themeToggle) {
    themeToggle.addEventListener('click', function () {
      var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      applyTheme(next);
      try {
        window.localStorage.setItem('ima-pms-theme', next);
      } catch (e) {
        /* ignore storage restrictions */
      }
      pushEvent('theme_toggle', { theme_selected: next });
    });
  }

  /* 2. Mobile Navigation Drawer */
  var menuBtn = document.getElementById('menu-toggle');
  var drawer = document.getElementById('mobile-drawer');

  function setDrawerOpen(isOpen) {
    if (!menuBtn || !drawer) return;
    menuBtn.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
    drawer.hidden = !isOpen;
  }

  if (menuBtn && drawer) {
    menuBtn.addEventListener('click', function () {
      setDrawerOpen(drawer.hidden);
    });

    drawer.querySelectorAll('a').forEach(function (link) {
      link.addEventListener('click', function () {
        setDrawerOpen(false);
      });
    });

    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && !drawer.hidden) {
        setDrawerOpen(false);
        menuBtn.focus();
      }
    });
  }

  /* 2b. Desktop Dropdown Toggle for Touch/Keyboard Accessibility */
  var dropdowns = Array.prototype.slice.call(document.querySelectorAll('[data-dropdown]'));
  function closeAllDropdowns(except) {
    dropdowns.forEach(function (dd) {
      if (dd !== except) {
        dd.classList.remove('is-open');
        var btn = dd.querySelector('.nav-dropdown-trigger');
        if (btn) btn.setAttribute('aria-expanded', 'false');
      }
    });
  }
  dropdowns.forEach(function (dd) {
    var btn = dd.querySelector('.nav-dropdown-trigger');
    if (!btn) return;
    btn.addEventListener('click', function (event) {
      event.stopPropagation();
      var willOpen = !dd.classList.contains('is-open');
      closeAllDropdowns(dd);
      dd.classList.toggle('is-open', willOpen);
      btn.setAttribute('aria-expanded', willOpen ? 'true' : 'false');
    });
  });
  document.addEventListener('click', function () {
    closeAllDropdowns(null);
  });
  document.addEventListener('keydown', function (event) {
    if (event.key === 'Escape') closeAllDropdowns(null);
  });

  /* 3. Property Type Interactive Tabs */
  var tabButtons = Array.prototype.slice.call(document.querySelectorAll('[role="tab"]'));
  var tabPanels = Array.prototype.slice.call(document.querySelectorAll('[role="tabpanel"]'));

  function activateTab(targetBtn, track) {
    var targetId = targetBtn.getAttribute('aria-controls');
    tabButtons.forEach(function (btn) {
      var selected = btn === targetBtn;
      btn.setAttribute('aria-selected', selected ? 'true' : 'false');
      btn.setAttribute('tabindex', selected ? '0' : '-1');
    });
    tabPanels.forEach(function (panel) {
      panel.hidden = panel.id !== targetId;
    });
    if (track) {
      pushEvent('property_type_select', {
        property_type: targetBtn.textContent.trim()
      });
    }
  }

  tabButtons.forEach(function (btn, idx) {
    btn.addEventListener('click', function () {
      activateTab(btn, true);
    });
    btn.addEventListener('keydown', function (event) {
      var nextIdx = idx;
      if (event.key === 'ArrowRight') nextIdx = (idx + 1) % tabButtons.length;
      else if (event.key === 'ArrowLeft') nextIdx = (idx - 1 + tabButtons.length) % tabButtons.length;
      else if (event.key === 'Home') nextIdx = 0;
      else if (event.key === 'End') nextIdx = tabButtons.length - 1;
      else return;
      event.preventDefault();
      activateTab(tabButtons[nextIdx], true);
      tabButtons[nextIdx].focus();
    });
  });

  /* 4. Click Event Capturing (CTAs, contact, login, nav, outbound) */
  document.querySelectorAll('[data-track-cta]').forEach(function (el) {
    el.addEventListener('click', function () {
      pushEvent('demo_cta_click', {
        cta_location: el.getAttribute('data-track-cta'),
        cta_text: (el.textContent || '').replace(/\s+/g, ' ').trim()
      });
    });
  });

  document.querySelectorAll('[data-track-contact]').forEach(function (el) {
    el.addEventListener('click', function () {
      pushEvent('contact_click', {
        contact_method: el.getAttribute('data-track-contact'),
        contact_value: (el.textContent || '').replace(/\s+/g, ' ').trim(),
        location: el.getAttribute('data-contact-location') || 'page'
      });
    });
  });

  document.querySelectorAll('[data-track-login]').forEach(function (el) {
    el.addEventListener('click', function () {
      pushEvent('login_click', {
        location: el.getAttribute('data-track-login')
      });
    });
  });

  document.querySelectorAll('[data-track-nav]').forEach(function (el) {
    el.addEventListener('click', function () {
      pushEvent('nav_link_click', {
        nav_target: el.getAttribute('data-track-nav')
      });
    });
  });

  document.querySelectorAll('[data-track-outbound]').forEach(function (el) {
    el.addEventListener('click', function () {
      pushEvent('outbound_click', {
        outbound_label: el.getAttribute('data-track-outbound'),
        click_url: el.getAttribute('href') || ''
      });
    });
  });

  /* 5. FAQ Accordion Event Capturing */
  document.querySelectorAll('.faq-item').forEach(function (item) {
    item.addEventListener('toggle', function () {
      var q = item.querySelector('.faq-question');
      pushEvent('faq_toggle', {
        faq_question: q ? q.textContent.trim() : '',
        faq_state: item.open ? 'open' : 'close'
      });
    });
  });

  /* 6. Scroll Depth Capturing (25, 50, 75, 90 percent - each fired once) */
  var scrollMarks = { 25: false, 50: false, 75: false, 90: false };
  var scrollTicking = false;

  function checkScrollDepth() {
    scrollTicking = false;
    var docHeight = Math.max(
      document.documentElement.scrollHeight - window.innerHeight,
      1
    );
    var pct = Math.min(100, Math.round((window.scrollY / docHeight) * 100));
    [25, 50, 75, 90].forEach(function (mark) {
      if (!scrollMarks[mark] && pct >= mark) {
        scrollMarks[mark] = true;
        pushEvent('scroll_depth', { scroll_percent: mark });
      }
    });
  }

  window.addEventListener(
    'scroll',
    function () {
      if (!scrollTicking) {
        scrollTicking = true;
        window.requestAnimationFrame(checkScrollDepth);
      }
    },
    { passive: true }
  );

  /* 7. Smooth Active Section Underline Indicator on Desktop Nav */
  var navLinks = Array.prototype.slice.call(document.querySelectorAll('.nav-desktop a[href^="#"]'));
  if ('IntersectionObserver' in window && navLinks.length) {
    var sections = navLinks
      .map(function (link) {
        return document.querySelector(link.getAttribute('href'));
      })
      .filter(Boolean);

    var navObserver = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            var id = '#' + entry.target.id;
            navLinks.forEach(function (link) {
              link.classList.toggle('is-active', link.getAttribute('href') === id);
            });
          }
        });
      },
      { rootMargin: '-35% 0px -55% 0px', threshold: 0 }
    );

    sections.forEach(function (sec) {
      navObserver.observe(sec);
    });
  }

  /* 8. Hide Sticky Mobile CTA Bar When Demo Section Is Visible */
  var mobileBar = document.getElementById('mobile-bar');
  var demoSection = document.getElementById('demo');
  if (mobileBar && demoSection && 'IntersectionObserver' in window) {
    var barObserver = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          mobileBar.classList.toggle('is-hidden', entry.isIntersecting);
        });
      },
      { threshold: 0.12 }
    );
    barObserver.observe(demoSection);
  }

  /* 9. Progressive-Enhancement AJAX Demo Form Submission + Lead Tracking (no PII in dataLayer) */
  var demoForm = document.getElementById('demo-form');
  var feedback = document.getElementById('demo-feedback');
  var submitBtn = document.getElementById('demo-submit');
  var formStarted = false;

  if (demoForm) {
    demoForm.addEventListener('focusin', function () {
      if (!formStarted) {
        formStarted = true;
        pushEvent('form_start', { form_id: 'demo-form' });
      }
    });
  }

  function clearErrors() {
    if (!demoForm) return;
    demoForm.querySelectorAll('.field-error').forEach(function (el) {
      el.textContent = '';
    });
    demoForm.querySelectorAll('[aria-invalid]').forEach(function (el) {
      el.removeAttribute('aria-invalid');
    });
  }

  function showFeedback(type, text) {
    if (!feedback) return;
    feedback.hidden = false;
    feedback.className = 'form-feedback form-feedback--' + type;
    feedback.textContent = text;
  }

  if (demoForm && window.fetch) {
    demoForm.addEventListener('submit', function (event) {
      event.preventDefault();
      clearErrors();
      if (feedback) feedback.hidden = true;

      var formData = new FormData(demoForm);
      var propType = (formData.get('property_type') || '').toString().trim();
      var city = (formData.get('city') || '').toString().trim();

      pushEvent('demo_form_submit_attempt', {
        property_type: propType || 'not_selected',
        city: city || 'not_entered'
      });

      var originalText = submitBtn ? submitBtn.textContent : 'Request my demo';
      if (submitBtn) {
        submitBtn.disabled = true;
        submitBtn.textContent = 'Sending request...';
      }

      fetch(demoForm.getAttribute('action'), {
        method: 'POST',
        headers: {
          'X-Requested-With': 'XMLHttpRequest',
          Accept: 'application/json'
        },
        body: formData
      })
        .then(function (res) {
          return res.json().then(function (data) {
            return { status: res.status, data: data };
          });
        })
        .then(function (result) {
          if (result.data && result.data.ok) {
            showFeedback('success', result.data.message);
            pushEvent('generate_lead', {
              lead_source: 'ima_pms_landing',
              property_type: propType || 'unspecified',
              city: city || 'unspecified'
            });
            demoForm.reset();
            formStarted = false;
          } else {
            var errors = (result.data && result.data.errors) || {};
            var errorFields = Object.keys(errors);
            showFeedback(
              'error',
              (result.data && result.data.message) || 'Please check the form and try again.'
            );
            errorFields.forEach(function (fieldName) {
              var errEl = document.getElementById('err-' + fieldName);
              var inputEl = demoForm.querySelector('[name="' + fieldName + '"]');
              if (errEl) errEl.textContent = errors[fieldName];
              if (inputEl) inputEl.setAttribute('aria-invalid', 'true');
            });
            pushEvent('demo_form_error', {
              error_type: 'validation',
              error_fields: errorFields.join(',')
            });
          }
        })
        .catch(function () {
          showFeedback(
            'error',
            'We could not send your request right now. Please call 011 4558 6499 or +91-9871-192-979, or email info@ima-appweb.com.'
          );
          pushEvent('demo_form_error', {
            error_type: 'network',
            error_fields: 'fetch_failed'
          });
        })
        .finally(function () {
          if (submitBtn) {
            submitBtn.disabled = false;
            submitBtn.textContent = originalText;
          }
        });
    });
  }
})();
