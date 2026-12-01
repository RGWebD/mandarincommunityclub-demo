(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  const intro = $(".intro");
  const dismiss = () => {
    if (!intro) return;
    intro.classList.add("is-out");
    window.setTimeout(() => { intro.hidden = true; intro.setAttribute("aria-hidden", "true"); }, 900);
    sessionStorage.setItem("mcc-intro", "1");
  };
  if (intro) {
    if (reduce || sessionStorage.getItem("mcc-intro") === "1") {
      intro.hidden = true;
      intro.setAttribute("aria-hidden", "true");
    } else {
      intro.hidden = false;
      intro.removeAttribute("aria-hidden");
      intro.addEventListener("click", dismiss);
      intro.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === "Escape" || e.key === " ") dismiss(); });
      window.setTimeout(dismiss, 2400);
    }
  }

  const burger = $(".nav-burger");
  const menu = $(".nav-menu");
  if (burger && menu) {
    const close = () => { menu.hidden = true; burger.setAttribute("aria-expanded", "false"); document.body.classList.remove("is-nav-open"); };
    burger.addEventListener("click", () => {
      const open = menu.hidden;
      menu.hidden = !open;
      burger.setAttribute("aria-expanded", String(open));
      document.body.classList.toggle("is-nav-open", open);
    });
    menu.addEventListener("click", (e) => { if (e.target.closest("a")) close(); });
    document.addEventListener("keydown", (e) => { if (e.key === "Escape") close(); });
  }

  const bar = $(".progress > span");
  if (bar) {
    const tick = () => {
      const max = document.documentElement.scrollHeight - window.innerHeight;
      bar.style.width = (max > 0 ? (window.scrollY / max) * 100 : 0) + "%";
    };
    window.addEventListener("scroll", tick, { passive: true });
    tick();
  }

  const demo = $(".demo button");
  if (demo) demo.addEventListener("click", () => $(".demo")?.remove());

  if (!reduce && "IntersectionObserver" in window) {
    const io = new IntersectionObserver((ents) => {
      ents.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("is-in"); io.unobserve(e.target); } });
    }, { threshold: 0.12 });
    $$("[data-r]").forEach((el) => io.observe(el));
  } else {
    $$("[data-r]").forEach((el) => el.classList.add("is-in"));
  }

  const form = $("form[data-mail]");
  if (form) {
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const fd = new FormData(form);
      const to = form.getAttribute("data-mail");
      const subject = form.getAttribute("data-subject") || "Inquiry from the website";
      const lines = [];
      for (const [k, v] of fd.entries()) lines.push(k + ": " + String(v).trim());
      const href = "mailto:" + to + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(lines.join("\n"));
      window.location.href = href;
    });
  }

  const lbLinks = $$("[data-lb]");
  if (lbLinks.length) {
    const box = document.createElement("div");
    box.className = "lb";
    box.hidden = true;
    box.innerHTML = '<button type="button" aria-label="Close">×</button><img alt="">';
    document.body.appendChild(box);
    const img = box.querySelector("img");
    const close = () => { box.hidden = true; img.removeAttribute("src"); };
    box.querySelector("button").addEventListener("click", close);
    box.addEventListener("click", (e) => { if (e.target === box) close(); });
    document.addEventListener("keydown", (e) => { if (e.key === "Escape" && !box.hidden) close(); });
    lbLinks.forEach((a) => {
      a.addEventListener("click", (e) => {
        e.preventDefault();
        img.alt = a.getAttribute("data-alt") || "";
        img.src = a.getAttribute("href");
        box.hidden = false;
      });
    });
  }

  const year = $("[data-year]");
  if (year) year.textContent = String(new Date().getFullYear());
})();
