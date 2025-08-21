
(function(){
  const root = document.body;
  const dateIso = root.getAttribute('data-event-date');
  const eventDate = new Date(dateIso);
  const daysEl = document.getElementById('days');
  const hoursEl = document.getElementById('hours');
  const minutesEl = document.getElementById('minutes');
  const secondsEl = document.getElementById('seconds');
  const yearEl = document.getElementById('year');
  const dateText = document.getElementById('dateText');
  const timeText = document.getElementById('timeText');
  const addToCal = document.getElementById('addToCal');
  const rsvpBtn = document.getElementById('rsvpBtn');
  const joinLink = document.getElementById('joinLink');
  const shareBtn = document.getElementById('shareBtn');

  function pad(n){ return n.toString().padStart(2,'0'); }
  function fmt(dt){
    return dt.toLocaleDateString(undefined, { weekday: 'short', year: 'numeric', month: 'short', day: 'numeric' });
  }
  function fmtTime(dt){
    return dt.toLocaleTimeString(undefined, { hour: '2-digit', minute: '2-digit' });
  }

  function updateAddToCalendar(){
    try {
      const start = eventDate.toISOString().replace(/[-:]|\.\d{3}/g, '');
      const end = new Date(eventDate.getTime() + 2*60*60*1000).toISOString().replace(/[-:]|\.\d{3}/g, '');
      const title = document.title;
      const details = document.getElementById('aboutText')?.textContent || 'Event';
      const location = 'Neon Hall, 88 Aurora Ave, Skyline City';
      const href = `https://www.google.com/calendar/render?action=TEMPLATE&text=${encodeURIComponent(title)}&dates=${start}/${end}&details=${encodeURIComponent(details)}&location=${encodeURIComponent(location)}`;
      addToCal.setAttribute('href', href);
    } catch(e) {}
  }

  function tick(){
    const now = new Date();
    let diff = Math.max(0, eventDate.getTime() - now.getTime());
    const d = Math.floor(diff / (1000*60*60*24)); diff -= d*24*60*60*1000;
    const h = Math.floor(diff / (1000*60*60)); diff -= h*60*60*1000;
    const m = Math.floor(diff / (1000*60)); diff -= m*60*1000;
    const s = Math.floor(diff / 1000);
    daysEl.textContent = pad(d);
    hoursEl.textContent = pad(h);
    minutesEl.textContent = pad(m);
    secondsEl.textContent = pad(s);
  }

  function init(){
    yearEl && (yearEl.textContent = new Date().getFullYear());
    dateText && (dateText.textContent = fmt(eventDate));
    timeText && (timeText.textContent = fmtTime(eventDate));
    updateAddToCalendar();
    tick();
    setInterval(tick, 1000);
  }

  // Public helpers for tutorial
  window.resetCountdown = function(newDateIso){
    if(!newDateIso) return;
    const nd = new Date(newDateIso);
    if(isNaN(nd)) return;
    root.setAttribute('data-event-date', newDateIso);
    dateText && (dateText.textContent = fmt(nd));
    timeText && (timeText.textContent = fmtTime(nd));
    updateAddToCalendar();
  }

  window.updateTheme = function(vars){
    if(!vars) return;
    Object.entries(vars).forEach(([k,v]) => document.body.style.setProperty(k, v));
  }

  rsvpBtn && rsvpBtn.addEventListener('click', () => {
    const name = prompt('Enter your name to RSVP:');
    if(name){
      const span = rsvpBtn.querySelector('span');
      const icon = rsvpBtn.querySelector('i');
      if(span) span.textContent = "RSVP'd";
      if(icon) icon.className = 'ri-checkbox-circle-line';
      rsvpBtn.disabled = true;
      alert(`Thanks, ${name}! See you there.`);
    }
  });

  shareBtn && shareBtn.addEventListener('click', async () => {
    const shareData = { title: document.title, text: 'Join me at this event!', url: location.href };
    if(navigator.share) { try { await navigator.share(shareData); } catch(e){} }
    else { navigator.clipboard && navigator.clipboard.writeText(location.href); alert('Link copied!'); }
  });

  init();
})();
