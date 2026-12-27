'use strict';

const menu = document.querySelector('.menu');
const nav = document.querySelector('#navigation');

function setMenu(open) {
  menu.setAttribute('aria-expanded', String(open));
  nav.classList.toggle('open', open);
}
menu.addEventListener('click', () => setMenu(!nav.classList.contains('open')));
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && nav.classList.contains('open')) {
    setMenu(false);
    menu.focus();
  }
});
document.addEventListener('click', event => {
  if (!menu.contains(event.target)) setMenu(false);
});
document.addEventListener('focusin', event => {
  if (!event.target.closest('header')) setMenu(false);
});

const mascot = document.querySelector('.mascot');
if (mascot) {
  const phrases = ["Hi, I'm Kavo!", "On duty!", "All good!", "High five!"];
  let index = 0;
  mascot.addEventListener('click', () => {
    index = (index + 1) % phrases.length;
    mascot.querySelector('.speech').textContent = phrases[index];
    if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
      mascot.querySelector('svg').animate([
        {transform:'translateY(0)'}, {transform:'translateY(-12px)'}, {transform:'translateY(0)'}
      ], 320);
    }
  });
}

const dialog = document.querySelector('dialog');
if (dialog) {
  const slides = dialog.querySelectorAll('.slide');
  const back = dialog.querySelector('.back');
  const next = dialog.querySelector('.next');
  let step = 0;
  function show(n) {
    step = n;
    slides.forEach((slide, i) => { slide.hidden = i !== step; });
    back.disabled = step === 0;
    next.hidden = step === slides.length - 1;
    if (next.hidden) dialog.querySelector('a').focus();
    else if (back.disabled && dialog.open) next.focus();
  }
  document.getElementById('demo').addEventListener('click', () => {
    show(0);
    dialog.showModal();
  });
  next.addEventListener('click', () => show(step + 1));
  back.addEventListener('click', () => show(step - 1));
  dialog.querySelector('.close').addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', event => {
    const rect = dialog.getBoundingClientRect();
    if (event.clientX < rect.left || event.clientX > rect.right ||
        event.clientY < rect.top || event.clientY > rect.bottom) dialog.close();
  });
}

function select(buttons, panels, activeIndex) {
  buttons.forEach((button, i) => {
    button.setAttribute('aria-pressed', String(i === activeIndex));
    panels[i].hidden = i !== activeIndex;
  });
}
document.querySelectorAll('.chat').forEach(chat => {
  const prompts = chat.querySelectorAll('.prompt');
  const answers = chat.querySelectorAll('.answer');
  prompts.forEach((prompt, i) => prompt.addEventListener('click', () => select(prompts, answers, i)));
});

document.querySelectorAll('.tabs').forEach(section => {
  const buttons = Array.from(section.querySelectorAll('.choices button'));
  const panels = section.querySelector('.panels').children;
  function activate() {
    const index = buttons.findIndex(b => b.dataset.id === location.hash.slice(1));
    select(buttons, panels, Math.max(0, index));
  }
  buttons.forEach(button => button.addEventListener('click', () => {
    location.hash = button.dataset.id;
  }));
  window.addEventListener('hashchange', activate);
  activate();
});

async function copy(button, value) {
  if (button.disabled) return;
  const label = button.firstChild;
  const previous = label.textContent;
  button.disabled = true;
  try {
    await navigator.clipboard.writeText(value);
    label.textContent = 'Copied! ';
  } catch {
    window.prompt('Select and copy the text below', value);
  }
  setTimeout(() => {
    label.textContent = previous;
    button.disabled = false;
  }, 1800);
}

document.querySelectorAll('.copy-prompt').forEach(button => {
  button.addEventListener('click', () => copy(button, button.previousElementSibling.textContent));
});

function webAddress(field) {
  field.setCustomValidity('');
  if (!field.value && !field.required) return '';
  try {
    const url = new URL(field.value);
    if (['https:', 'http:'].includes(url.protocol) && !url.username && !url.password) return url.href;
  } catch { /* Report invalid input below. */ }
  field.setCustomValidity('Enter a full HTTP or HTTPS address without credentials.');
  return '';
}

function htmlEscape(value) {
  return value.replaceAll('&','&amp;').replaceAll('<','&lt;')
    .replaceAll('>','&gt;').replaceAll('"','&quot;');
}

function preview(form) {
  const fields = form.elements;
  const output = form.querySelector('output');
  if (form.id === 'snippet-tool') {
    const title = fields.titleText.value.trim();
    const description = fields.description.value.trim();
    const url = webAddress(fields.url);
    form.querySelector('.snippet small').textContent = url || 'Enter a valid URL';
    form.querySelector('.snippet b').textContent = title;
    form.querySelector('.snippet p').textContent = description;
    return '<title>' + htmlEscape(title) + '</title>\n<meta name="description" content="' +
      htmlEscape(description) + '">';
  }
  if (form.id === 'utm-tool') {
    const address = webAddress(fields.url);
    if (!address) {
      output.textContent = 'Enter a valid destination URL.';
      return '';
    }
    const url = new URL(address);
    for (const key of ['utm_source','utm_medium','utm_campaign']) {
      const value = fields[key].value.trim();
      if (value) url.searchParams.set(key, value);
    }
    output.textContent = url.href;
  }
  if (form.id === 'robots-tool') {
    const paths = fields.paths.value.split(/\r?\n/).map(s => s.trim()).filter(Boolean);
    const sitemap = webAddress(fields.sitemap);
    const rules = paths.length ? paths.map(path => 'Disallow: /' + path.replace(/^\/+/, '')) : ['Allow: /'];
    if (sitemap) rules.push('', 'Sitemap: ' + sitemap);
    output.textContent = ['User-agent: *', ...rules].join('\n');
  }
  return output.textContent;
}

document.querySelectorAll('.tool').forEach(form => {
  preview(form);
  form.addEventListener('input', () => preview(form));
  form.addEventListener('submit', event => {
    event.preventDefault();
    const value = preview(form);
    if (form.reportValidity() && value) copy(form.querySelector('button'), value);
  });
});
