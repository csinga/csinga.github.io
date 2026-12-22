"use strict";
const one = s => document.querySelector(s);
const all = s => Array.from(document.querySelectorAll(s));

if (one(".feature")) {
  const slides = all(".slide");
  let active = 0;
  function change(delta) {
    slides[active].hidden = true;
    active = (active + slides.length + delta) % slides.length;
    slides[active].hidden = false;
  }
  one(".controls").hidden = false;
  all(".controls button").forEach((b,i) => b.onclick = () => change(i ? 1 : -1));
}

if (one(".filters")) {
  const search = one(".search input");
  const filters = all(".filters button");
  const cards = all(".card");
  let category = "All";
  one(".filters").hidden = one(".search").hidden = false;
  const normalize = s => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f'’]/g,"").replace(/[-_,.]/g," ");
  function filter() {
    const terms = normalize(search.value.trim()).split(/\s+/);
    let count = 0;
    for (const card of cards) {
      const value = normalize(card.textContent+" "+card.dataset.tags);
      card.hidden = (category !== "All" && card.dataset.theme !== category) || !terms.every(t => value.includes(t));
      if (!card.hidden) count++;
    }
    one("sup").textContent = count;
    one("#count").textContent = count + (count === 1 ? " project" : " projects");
    one("#empty").hidden = count > 0;
    for (const b of filters) b.setAttribute("aria-pressed", String(b.textContent === category));
  }
  for (const b of filters) b.onclick = () => {category = b.textContent; filter();};
  search.addEventListener("input", filter);
  one("#empty button").onclick = () => {search.value = ""; category = "All"; filter(); search.focus();};
  filter();
  window.addEventListener("pageshow", filter);
}

const viewer = one("dialog");
if (viewer && viewer.showModal) {
  const plates = all(".plate");
  const frame = one(".stage");
  const picture = one(".stage img");
  const zoom = one("#zoom");
  let selected = 0;
  function size(up) {
    frame.classList.toggle("big", up);
    zoom.textContent = up ? "Fit image" : "Zoom in";
    frame.scrollTo(0,0);
  }
  function imageAt(index) {
    selected = (index + plates.length) % plates.length;
    const a = plates[selected];
    const alt = a.querySelector("img").alt;
    one("#full").href = picture.src = a.href;
    picture.alt = alt;
    one(".description").textContent = (selected+1) + " / " + plates.length + " · " + alt;
    size(false);
  }
  plates.forEach((a,i) => a.addEventListener("click",event => {
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    imageAt(i);
    viewer.showModal();
    one("#close").focus();
  }));
  one("#prev").hidden = one("#next").hidden = plates.length < 2;
  one("#prev").onclick = () => imageAt(selected-1);
  one("#next").onclick = () => imageAt(selected+1);
  one("#close").onclick = () => viewer.close();
  picture.onclick = zoom.onclick = () => size(!frame.classList.contains("big"));
  viewer.addEventListener("keydown",e => {
    if (plates.length < 2 || (frame.classList.contains("big") && document.activeElement === frame)) return;
    if (e.key === "ArrowLeft" || e.key === "ArrowRight") {
      e.preventDefault();
      imageAt(selected + (e.key === "ArrowLeft" ? -1 : 1));
    }
  });
}

const form = one("form");
if (form) {
  const value = id => one("#"+id).value.trim();
  const notice = one("#notice");
  function message() {
    return [value("message"), "", value("first")+" "+value("last"), value("reply"),value("phone")].join("\n").trim();
  }
  form.onsubmit = e => {
    e.preventDefault();
    notice.textContent = "If your email app does not open, copy the message and use the email address above.";
    location.href = one("#email").href + "?subject=" + encodeURIComponent("Portfolio inquiry") + "&body=" + encodeURIComponent(message());
  };
  one("#copy").onclick = async () => {
    if (!value("message")) { one("#message").focus(); return; }
    try {
      await navigator.clipboard.writeText(message());
      notice.textContent = "Copied. Paste your message into an email.";
    } catch {
      one("#message").select();
      notice.textContent = "Your message is selected. Use Copy in your browser.";
    }
  };
  form.hidden = false;
}
