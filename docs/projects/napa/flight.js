"use strict";
(() => {
  const video = document.getElementById("napa-flight");
  const route = document.querySelector("#comparison .route");
  if (!video || !route || !video.canPlayType("video/mp4")) return;
  const stops = Array.from(route.querySelectorAll("button[data-start]"));

  function markLocation() {
    const now = video.currentTime;
    for (const [i, button] of stops.entries()) {
      const next = stops[i + 1];
      const active = now >= 42.6 || video.ended ? i === 0 :
        now >= Number(button.dataset.start) && (!next || now < Number(next.dataset.start));
      if (active) button.setAttribute("aria-current", "location");
      else button.removeAttribute("aria-current");
    }
  }

  for (const button of stops) {
    button.addEventListener("click", () => {
      video.currentTime = Number(button.dataset.start);
      video.play().catch(() => {
        // Playback still works through the browser's own controls if autoplay is restricted.
        if (video.paused) video.focus({preventScroll:true});
      });
      const rect = video.getBoundingClientRect();
      if (rect.top < 0 || rect.bottom > window.innerHeight) {
        video.scrollIntoView({block:"center"});
      }
      markLocation();
    });
  }
  video.addEventListener("timeupdate", markLocation);
  video.addEventListener("ended", markLocation);
  video.addEventListener("error", () => { route.hidden = true; });
  markLocation();
  route.hidden = Boolean(video.error);
})();
