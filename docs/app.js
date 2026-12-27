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

// Each scene has the same duration. The controls, text and charts share one clock.
function installDemo(product) {
  const get = selector => product.querySelector(selector);
  const play = get('#play');
  const timeline = get('input');
  const conversation = get('.conversation');
  const chapters = [
    ['Site overview', get('.question').textContent, get('.reply strong').textContent, get('.reply p').textContent, 'Check performance'],
    ['New slowdown', 'What changed after my update?', 'Your homepage slowed down.', 'Load time rose from 1.4 to 4.6 seconds. A new image, hero.png, accounts for the extra 3.2 seconds.', 'Ask Kavo how to fix it'],
    ['Ask Kavo', 'How can I fix it?', 'Replace the 3 MB image.', 'Resize it to its display width, export it as WebP and update the page. Then check the load time again.', 'Preview the result'],
    ['Check again', 'Did the smaller image help?', 'Yes! Back to 1.4 seconds.', 'The homepage loads 3.2 seconds faster. Uptime and SEO stayed steady after the change.', 'Replay demo'],
  ];
  // Keep the chart consistent with the measured time in each sample scene.
  const series = get('.speed polyline');
  const original = series.getAttribute('points');
  const baseline = original.split(' ').slice(0, 23).join(' ');
  const spike = ' 230,28 240,5 250,4 260,7 270,6 280,4 290,5';
  const recovery = ' 230,6 240,5 250,29 260,33 270,35 280,32 290,34';
  const duration = Number(timeline.max);
  const length = duration / chapters.length;
  let scene = 0;
  let position = 0;
  let clock, started;

  function render(time) {
    position = Math.min(duration, Math.max(0, time));
    timeline.value = position;
    timeline.style.setProperty("--played", (position / duration * 100) + "%");
    const next = Math.min(Math.floor(position / length), chapters.length - 1);
    const [name, question, title, answer, action] = chapters[next];
    const stamp = '0:' + String(Math.floor(position)).padStart(2, '0');
    const timer = get('.time');
    const timeLabel = stamp + ' / 0:24';
    if (timer.textContent !== timeLabel) timer.textContent = timeLabel;
    timeline.setAttribute('aria-valuetext', name + ', ' + stamp);
    if (next === scene) return;
    scene = next;
    const slow = scene === 1 || scene === 2;
    product.classList.toggle('slow', slow);
    product.classList.toggle('fixed', scene === 3);
    get('.checks').hidden = slow;
    get('.issue').hidden = !slow;
    const points = slow ? baseline + spike : scene === 3 ? baseline + recovery : original;
    series.setAttribute('points', points);
    get('.speed polygon').setAttribute('points', '0,56 ' + points + ' 290,56');
    get('#load-time').textContent = slow ? '4.6 s' : '1.4 s';
    get('#chapter').textContent = name;
    get('.question').textContent = question;
    get('.reply strong').textContent = title;
    get('.reply p').textContent = answer;
    get('.ask-next').firstChild.textContent = action + ' ';
    conversation.classList.remove('updated');
    requestAnimationFrame(() => conversation.classList.add('updated'));
  }

  function pause() {
    clearInterval(clock);
    clock = null;
    play.classList.remove('playing');
    play.setAttribute('aria-label', 'Play walkthrough');
    conversation.setAttribute('aria-live', 'polite');
  }

  function start() {
    pause();
    if (position >= duration) render(0);
    conversation.setAttribute('aria-live', 'off');
    play.classList.add('playing');
    play.setAttribute('aria-label', 'Pause walkthrough');
    started = performance.now() - position * 1000;
    clock = setInterval(() => {
      render((performance.now() - started) / 1000);
      if (position >= duration) pause();
    }, 100);
  }

  function advance(direction) {
    pause();
    render(((scene + direction + chapters.length) % chapters.length) * length);
  }

  get('.ask-next').addEventListener('click', () => {
    advance(1);
    if (scene === 0) start();
  });
  get('#next').addEventListener('click', () => advance(1));
  get('#prev').addEventListener('click', () => advance(-1));
  timeline.addEventListener('input', () => {
    pause();
    render(Number(timeline.value));
  });
  play.addEventListener('click', () => clock ? pause() : start());
  document.querySelector('#demo').addEventListener('click', () => {
    render(0);
    product.scrollIntoView({block: 'center'});
    play.focus({preventScroll:true});
    start();
  });
  document.addEventListener('visibilitychange', () => { if (document.hidden) pause(); });
  new IntersectionObserver(entries => {
    if (!entries[0].isIntersecting) pause();
  }).observe(product);
}

const product = document.querySelector('.product');
if (product) installDemo(product);

const motion = document.querySelector('#motion');
function setMotion(stopped) {
  document.body.classList.toggle('still', stopped);
  motion.textContent = stopped ? 'Resume motion' : 'Pause motion';
}
motion.addEventListener('click', () => setMotion(!document.body.classList.contains('still')));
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

// Browsers with WebMCP can read the same public guide as visitors. No user or account data.
if (navigator.modelContext?.registerTool) {
  const guide = document.querySelector('link[rel="alternate"][type="text/plain"]').href;
  navigator.modelContext.registerTool({
    name: 'read_mykavo_guide',
    description: 'Read the public MyKavo website monitoring features, FAQs and page links. No live website data.',
    inputSchema: {type:'object',properties:{},additionalProperties:false},
    annotations: {readOnlyHint:true},
    async execute() {
      const response = await fetch(new URL('product.json', guide));
      if (!response.ok) throw new Error('The MyKavo guide is currently unavailable.');
      return {content:[{type:'text',text:await response.text()}]};
    }
  });
}
