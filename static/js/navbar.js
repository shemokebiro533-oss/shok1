(function () {
  const navbar = document.querySelector(".navbar");
  if (!navbar) return;

  // Scroll hide/show on mobile, add shadow on desktop
  let lastY = window.scrollY;
  let ticking = false;
  const isMobile = () => window.matchMedia("(max-width: 1023px)").matches;

  function onScroll() {
    const y = window.scrollY;
    if (y > 8) navbar.classList.add("navbar--scrolled");
    else navbar.classList.remove("navbar--scrolled");

    if (isMobile()) {
      if (y > lastY + 4 && y > 100) {
        navbar.style.transform = "translateX(-50%) translateY(140%)";
      } else if (y < lastY - 4) {
        navbar.style.transform = "translateX(-50%) translateY(0)";
      }
    } else {
      navbar.style.transform = "translateX(-50%)";
    }
    lastY = y;
    ticking = false;
  }

  window.addEventListener("scroll", () => {
    if (!ticking) {
      requestAnimationFrame(onScroll);
      ticking = true;
    }
  }, { passive: true });

  // Add shadow style
  const style = document.createElement("style");
  style.textContent = `.navbar--scrolled .navbar__island { box-shadow: 0 8px 28px rgba(14,26,20,.16); }`;
  document.head.appendChild(style);

  // Add transition to navbar for hide/show
  navbar.style.transition = "transform .25s ease";
})();