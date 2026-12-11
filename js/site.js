(() => {
  // Kept here rather than in the HTML so Cloudflare's email obfuscation leaves it alone.
  const EMAIL = 'axpdogservice@outlook.com';
  const MOBILE = '+447736771170';

  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => [...root.querySelectorAll(sel)];
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const money = n => '£' + (Number.isInteger(n) ? n : n.toFixed(2));
  const params = new URLSearchParams(location.search);

  /* menu */
  const menu = $('.menu-btn');
  const nav = $('#nav');
  const setMenu = open => {
    nav.classList.toggle('open', open);
    menu.setAttribute('aria-expanded', String(open));
  };
  menu.addEventListener('click', () => setMenu(!nav.classList.contains('open')));
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && nav.classList.contains('open')) { setMenu(false); menu.focus(); }
  });
  $$('[data-year]').forEach(el => { el.textContent = new Date().getFullYear(); });

  /* scroll: progress bar, header, dashed lines that draw themselves */
  const bar = document.body.appendChild(document.createElement('div'));
  bar.className = 'progress';
  const header = $('.header');
  const drawn = $$('[data-draw]');
  const onScroll = () => {
    const max = document.documentElement.scrollHeight - innerHeight;
    bar.style.transform = `scaleX(${max > 0 ? scrollY / max : 0})`;
    header.classList.toggle('stuck', scrollY > 40);
    drawn.forEach(el => {
      const r = el.getBoundingClientRect();
      const p = (innerHeight * 0.85 - r.top) / Math.max(r.height, innerHeight * 0.4);
      el.style.setProperty('--p', calm ? 1 : Math.min(1, Math.max(0, p)).toFixed(3));
    });
  };
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* reveal on scroll, with prices counting up */
  const countUp = el => {
    const end = Number(el.dataset.count);
    const start = performance.now();
    const tick = now => {
      const t = Math.min(1, (now - start) / 900);
      const v = end * (1 - Math.pow(1 - t, 3));
      el.textContent = Number.isInteger(end) ? Math.round(v) : v.toFixed(2);
      if (t < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  };
  if ('IntersectionObserver' in window) {
    const seen = new IntersectionObserver(entries => entries.forEach(e => {
      if (!e.isIntersecting) return;
      seen.unobserve(e.target);
      if (e.target.dataset.count) { if (!calm) countUp(e.target); } else e.target.classList.add('in');
    }), { rootMargin: '0px 0px -6% 0px' });
    $$('.reveal, [data-count]').forEach(el => seen.observe(el));
    document.documentElement.classList.add('js');
  }

  $$('.trail i').forEach((el, i) => { el.style.setProperty('--n', i); el.style.setProperty('--s', i % 2 ? 1 : -1); });

  /* hero: rotating word and photos that follow the pointer */
  const words = $$('.rotator span');
  if (words.length && !calm) {
    let i = 0;
    setInterval(() => {
      words[i].classList.remove('on');
      i = (i + 1) % words.length;
      words[i].classList.add('on');
    }, 2600);
  }
  const collage = $('[data-parallax]');
  if (collage) {
    $$('[data-depth]', collage).forEach(el => el.style.setProperty('--depth', el.dataset.depth));
    if (!calm && matchMedia('(pointer: fine)').matches) {
      addEventListener('pointermove', e => {
        collage.style.setProperty('--mx', (e.clientX / innerWidth - 0.5).toFixed(3));
        collage.style.setProperty('--my', (e.clientY / innerHeight - 0.5).toFixed(3));
      }, { passive: true });
    }
  }

  /* service tabs */
  const explorer = $('[data-tabs]');
  if (explorer) {
    const tabs = $$('[role=tab]', explorer);
    const panels = $$('[role=tabpanel]', explorer);
    const show = n => {
      tabs.forEach((t, i) => { t.setAttribute('aria-selected', String(i === n)); t.tabIndex = i === n ? 0 : -1; });
      panels.forEach((p, i) => { p.hidden = i !== n; });
    };
    tabs.forEach((t, i) => {
      t.addEventListener('click', () => show(i));
      t.addEventListener('keydown', e => {
        const step = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key];
        if (!step) return;
        e.preventDefault();
        const n = (i + step + tabs.length) % tabs.length;
        show(n);
        tabs[n].focus();
      });
    });
    explorer.classList.add('ready');
    show(0);
  }

  /* care planner */
  const planner = $('[data-planner]');
  if (planner) {
    const PLANS = {
      walk: { title: 'Dog Walking', slug: 'ser-pet-walking', price: 12.5, unit: 'hour', ask: 'How many hours?', notes: ['Expenses are added on top', 'Routes chosen to suit your dog'] },
      day: { title: 'Dog Day Care', slug: 'ser-dog-daycare', price: 28, unit: 'day', ask: 'How many days?', notes: ['Your dog needs to be house trained', 'Custom meals, toys and exercise'] },
      night: { title: 'Dog Boarding', slug: 'ser-dog-boarding', price: 35, unit: 'day', ask: 'How many days?', notes: ['Your dog needs to be house trained', 'In our home, never a kennel'] },
      dropin: { title: 'Drop-In Visits', slug: 'ser-drop-ins', price: null, unit: 'visit', ask: 'How many visits?', notes: ['Feeding, play and fresh water', 'Priced to your needs'] },
      chip: { title: 'Microchipping', slug: 'ser-microchipping', price: 10, unit: 'pet', ask: 'How many pets?', notes: ['Includes a £20 gift voucher'] },
    };
    const RULES = {
      small: { off: [], why: '' },
      large: { off: ['day', 'night'], why: 'Day care and overnight stays are for small dogs only.' },
      critter: { off: ['walk'], why: 'Walks are for dogs. Everything else is open to small pets.' },
    };
    let qty = 1;
    const out = sel => $(sel, planner);
    const checked = name => $(`[name=${name}]:checked`, planner);

    const render = () => {
      const pet = checked('pet').value;
      const rule = RULES[pet];
      $$('[name=need]', planner).forEach(r => { r.disabled = rule.off.includes(r.value); });
      if (checked('need')?.disabled || !checked('need')) $('[name=need]:not(:disabled)', planner).checked = true;
      const need = checked('need').value;
      const plan = { ...PLANS[need] };
      if (pet === 'critter' && (need === 'day' || need === 'night')) {
        Object.assign(plan, { title: need === 'day' ? 'Small Pet Day Stay' : 'Small Pet Boarding', slug: 'ser-smallpets', notes: ['Feeding and cleaning included', 'Their own routine'] });
      }
      const units = `${qty} ${plan.unit}${qty > 1 ? 's' : ''}`;
      const total = plan.price === null ? 'Ask us' : money(plan.price * qty);
      out('[data-why]').textContent = rule.why;
      out('[data-qty]').textContent = qty;
      out('[data-qty-label]').textContent = plan.ask;
      out('[data-step="-1"]').disabled = qty === 1;
      out('[data-title]').textContent = plan.title;
      out('[data-sum]').textContent = plan.price === null ? `${units}, priced to your needs`
        : `${units} × ${money(plan.price)}${need === 'chip' ? '' : ', for one pet'}`;
      out('[data-notes]').replaceChildren(...[...plan.notes, 'Free consultation first'].map(n => Object.assign(document.createElement('li'), { textContent: n })));
      const el = out('[data-total]');
      if (el.textContent !== total) {
        el.textContent = total;
        el.classList.remove('pop');
        void el.offsetWidth;
        el.classList.add('pop');
      }
      const summary = `${plan.title}, ${units}${plan.price === null ? '' : ` (guide price ${total})`}`;
      out('[data-send]').href = `contact.html?${new URLSearchParams({ service: plan.slug, plan: summary })}`;
    };

    planner.addEventListener('change', render);
    $$('[data-step]', planner).forEach(b => b.addEventListener('click', () => {
      qty = Math.min(30, Math.max(1, qty + Number(b.dataset.step)));
      render();
    }));
    planner.hidden = false;
    render();
  }

  /* photo strip and lightbox */
  const strip = $('.filmstrip');
  if (strip) {
    const box = $('.lightbox');
    let from = null;
    let moved = false;
    $$('[data-scroll]').forEach(b => b.addEventListener('click', () => strip.scrollBy({ left: b.dataset.scroll * 360, behavior: calm ? 'auto' : 'smooth' })));
    strip.addEventListener('pointerdown', e => {
      moved = false;
      if (e.pointerType === 'mouse') from = { x: e.clientX, left: strip.scrollLeft };
    });
    addEventListener('pointermove', e => {
      if (!from) return;
      if (Math.abs(e.clientX - from.x) > 6) { moved = true; strip.classList.add('dragging'); }
      strip.scrollLeft = from.left - (e.clientX - from.x);
    });
    addEventListener('pointerup', () => { from = null; strip.classList.remove('dragging'); });
    strip.addEventListener('click', e => {
      const shot = e.target.closest('.shot');
      if (!shot || moved) return;
      const img = $('img', box);
      img.src = shot.dataset.full;
      img.alt = $('img', shot).alt;
      $('p', box).textContent = $('span', shot).textContent;
      box.showModal();
    });
    box.addEventListener('click', e => { if (e.target === box || e.target.closest('.x')) box.close(); });
  }

  /* FAQ search and filter */
  const faq = $('[data-faq]');
  if (faq) {
    const search = $('#q');
    const chips = $$('[data-filter]', faq);
    let topic = 'all';
    const apply = () => {
      const term = search.value.trim().toLowerCase();
      let shown = 0;
      $$('details', faq).forEach(d => {
        const ok = (topic === 'all' || d.dataset.topic === topic) && d.textContent.toLowerCase().includes(term);
        d.hidden = !ok;
        if (ok) { shown++; d.classList.add('in'); }
      });
      $('.empty', faq).hidden = shown > 0;
    };
    search.addEventListener('input', apply);
    chips.forEach(c => c.addEventListener('click', () => {
      topic = c.dataset.filter;
      chips.forEach(o => o.setAttribute('aria-pressed', String(o === c)));
      apply();
    }));
    $$('[data-js]').forEach(el => { el.hidden = false; });
  }

  /* calling hours, in UK time */
  const live = $('[data-live]');
  if (live) {
    const hour = Number(new Intl.DateTimeFormat('en-GB', { hour: '2-digit', hourCycle: 'h23', timeZone: 'Europe/London' }).format(new Date()));
    const open = hour >= 9 && hour < 18;
    live.textContent = open ? 'Good time to call right now' : 'Outside calling hours, send us a message';
    live.classList.toggle('open', open);
    live.hidden = false;
  }

  /* enquiry form */
  const form = $('#enquiry');
  if (!form) return;

  const services = $$('[name=service]', form);
  const wanted = services.find(r => r.value && r.value === params.get('service'));
  if (wanted) wanted.checked = true;
  const plan = (params.get('plan') || '').slice(0, 200);
  if (plan) form.elements.message.value = `My plan: ${plan}`;

  const required = $$('[required]', form);
  const meter = $('.meter i', form);
  const progress = () => { meter.style.transform = `scaleX(${required.filter(f => f.value.trim()).length / required.length})`; };
  form.addEventListener('input', e => { e.target.removeAttribute('aria-invalid'); progress(); });
  progress();

  let message = '';
  const build = () => {
    const v = n => form.elements[n].value.trim();
    return [
      'Hi AXP, I would like to arrange a free consultation.',
      '',
      `Name: ${v('name')}`,
      `Phone: ${v('phone')}`,
      `Service: ${services.find(r => r.checked).dataset.name}`,
      `Pet: ${v('pet')}`,
      v('date') ? `Preferred start: ${v('date').split('-').reverse().join('/')}` : null,
      v('message') ? `Notes: ${v('message')}` : null,
    ].filter(line => line !== null).join('\n');
  };

  form.addEventListener('submit', e => {
    e.preventDefault();
    const missing = required.filter(f => {
      const bad = !f.value.trim();
      f.setAttribute('aria-invalid', String(bad));
      return bad;
    });
    $('.error', form).hidden = !missing.length;
    if (missing.length) { missing[0].focus(); return; }

    message = build();
    const body = encodeURIComponent(message);
    location.href = e.submitter?.value === 'text'
      ? `sms:${MOBILE}?&body=${body}`
      : `mailto:${EMAIL}?subject=${encodeURIComponent('Website enquiry')}&body=${body}`;
    $('.status', form).hidden = false;
  });

  $('#copy').addEventListener('click', async e => {
    try {
      await navigator.clipboard.writeText(message);
      e.target.textContent = 'Message copied';
    } catch {
      e.target.textContent = 'Copy failed, please email or call us';
    }
  });
})();
