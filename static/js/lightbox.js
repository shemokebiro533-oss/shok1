(function () {
  const lb = document.querySelector("[data-lightbox]");
  const gallery = document.querySelector("[data-gallery]");
  if (!lb || !gallery) return;

  const items = Array.from(gallery.querySelectorAll(".gallery__item"));
  const imgEl = lb.querySelector("img");
  const capEl = lb.querySelector("figcaption");
  const closeBtn = lb.querySelector(".lightbox__close");
  const prevBtn = lb.querySelector(".lightbox__prev");
  const nextBtn = lb.querySelector(".lightbox__next");
  let idx = 0;

  function show(i) {
    idx = (i + items.length) % items.length;
    const el = items[idx];
    imgEl.src = el.dataset.full;
    imgEl.alt = el.dataset.caption || "";
    capEl.textContent = el.dataset.caption || "";
    lb.classList.add("is-open");
    lb.setAttribute("aria-hidden", "false");
    document.body.style.overflow = "hidden";
  }
  function hide() {
    lb.classList.remove("is-open");
    lb.setAttribute("aria-hidden", "true");
    document.body.style.overflow = "";
  }

  items.forEach((el, i) => el.addEventListener("click", () => show(i)));
  closeBtn.addEventListener("click", hide);
  prevBtn.addEventListener("click", () => show(idx - 1));
  nextBtn.addEventListener("click", () => show(idx + 1));
  lb.addEventListener("click", (e) => { if (e.target === lb) hide(); });

  document.addEventListener("keydown", (e) => {
    if (!lb.classList.contains("is-open")) return;
    if (e.key === "Escape") hide();
    if (e.key === "ArrowLeft") show(idx - 1);
    if (e.key === "ArrowRight") show(idx + 1);
  });

  // Touch swipe
  let sx = null;
  lb.addEventListener("touchstart", (e) => { sx = e.touches[0].clientX; }, { passive: true });
  lb.addEventListener("touchend", (e) => {
    if (sx === null) return;
    const dx = e.changedTouches[0].clientX - sx;
    if (dx > 50) show(idx - 1);
    else if (dx < -50) show(idx + 1);
    sx = null;
  }, { passive: true });
})();