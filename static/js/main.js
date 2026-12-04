(function () {
  // Reveal on scroll
  const reveals = document.querySelectorAll(".reveal");
  if (reveals.length && "IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (e.isIntersecting) { e.target.classList.add("is-visible"); io.unobserve(e.target); }
      });
    }, { threshold: 0.12 });
    reveals.forEach((el) => io.observe(el));
  } else {
    reveals.forEach((el) => el.classList.add("is-visible"));
  }

  // Counters
  const counters = document.querySelectorAll("[data-counter]");
  if (counters.length && "IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (!e.isIntersecting) return;
        const el = e.target;
        const target = parseInt(el.dataset.counter, 10);
        const suffix = el.dataset.suffix || "";
        let cur = 0;
        const step = Math.max(1, Math.floor(target / 60));
        const tick = () => {
          cur += step;
          if (cur >= target) { el.textContent = target + suffix; return; }
          el.textContent = cur + suffix;
          requestAnimationFrame(tick);
        };
        tick();
        io.unobserve(el);
      });
    }, { threshold: 0.4 });
    counters.forEach((el) => io.observe(el));
  }

  // Simple carousel
  document.querySelectorAll("[data-carousel]").forEach((root) => {
    const track = root.querySelector(".carousel__track");
    const prev = root.querySelector(".carousel__arrow--prev");
    const next = root.querySelector(".carousel__arrow--next");
    const dotsWrap = root.querySelector(".carousel__dots");
    if (!track || !prev || !next) return;

    const slides = Array.from(track.children);
    const slideW = () => slides[0].getBoundingClientRect().width + 20;

    slides.forEach((_, i) => {
      const b = document.createElement("button");
      b.setAttribute("aria-label", `Slide ${i + 1}`);
      if (i === 0) b.classList.add("is-active");
      b.addEventListener("click", () => {
        track.scrollTo({ left: i * slideW(), behavior: "smooth" });
      });
      dotsWrap && dotsWrap.appendChild(b);
    });

    const syncDots = () => {
      if (!dotsWrap) return;
      const idx = Math.round(track.scrollLeft / slideW());
      Array.from(dotsWrap.children).forEach((d, i) => d.classList.toggle("is-active", i === idx));
    };
    track.addEventListener("scroll", syncDots, { passive: true });

    prev.addEventListener("click", () => track.scrollBy({ left: -slideW(), behavior: "smooth" }));
    next.addEventListener("click", () => track.scrollBy({ left: slideW(), behavior: "smooth" }));

    // Pause on hover
    let autoplay = setInterval(() => {
      const max = track.scrollWidth - track.clientWidth;
      if (track.scrollLeft >= max - 10) track.scrollTo({ left: 0, behavior: "smooth" });
      else track.scrollBy({ left: slideW(), behavior: "smooth" });
    }, 5000);
    root.addEventListener("mouseenter", () => clearInterval(autoplay));
    root.addEventListener("mouseleave", () => {
      autoplay = setInterval(() => {
        const max = track.scrollWidth - track.clientWidth;
        if (track.scrollLeft >= max - 10) track.scrollTo({ left: 0, behavior: "smooth" });
        else track.scrollBy({ left: slideW(), behavior: "smooth" });
      }, 5000);
    });
  });
})();