/* Luozhuan — small, dependency-free enhancements. */

(() => {
  "use strict";

  document.documentElement.classList.add("js");

  const body = document.body;
  const toggle = document.querySelector(".nav-toggle");
  const nav = document.getElementById("primary-nav");

  const setNav = (open, returnFocus = false) => {
    if (!toggle || !nav) return;
    body.dataset.navOpen = open ? "true" : "false";
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
    if (open) {
      const first = nav.querySelector("a");
      if (first) first.focus({ preventScroll: true });
    } else if (returnFocus) {
      toggle.focus({ preventScroll: true });
    }
  };

  if (toggle && nav) {
    toggle.addEventListener("click", () => {
      setNav(body.dataset.navOpen !== "true", true);
    });
    nav.addEventListener("click", (event) => {
      if (event.target.closest("a")) setNav(false);
    });
    window.addEventListener("keydown", (event) => {
      if (event.key === "Escape") setNav(false, true);
    });
    window.addEventListener("resize", () => {
      if (window.innerWidth > 980) setNav(false, true);
    });
  }

  const tocLinks = Array.from(document.querySelectorAll(".toc a[href^='#']"));
  if (tocLinks.length) {
    const targets = tocLinks
      .map((link) => {
        const target = document.getElementById(link.getAttribute("href").slice(1));
        return target ? { link, target } : null;
      })
      .filter(Boolean);

    if ("IntersectionObserver" in window && targets.length) {
      const observer = new IntersectionObserver(
        (entries) => {
          for (const entry of entries) {
            if (!entry.isIntersecting) continue;
            const match = targets.find((item) => item.target === entry.target);
            if (!match) continue;
            tocLinks.forEach((link) => link.classList.remove("is-current"));
            match.link.classList.add("is-current");
          }
        },
        { rootMargin: "-18% 0px -65% 0px", threshold: 0 }
      );
      targets.forEach((item) => observer.observe(item.target));
    }
  }

  const form = document.getElementById("search-form");
  const input = document.getElementById("search-input");
  const results = document.getElementById("search-results");
  const status = document.getElementById("search-status");

  if (form && input && results && status) {
    let index = null;
    let loading = false;

    const escapeHtml = (value) =>
      String(value).replace(/[&<>"']/g, (character) => {
        const map = {
          "&": "&amp;",
          "<": "&lt;",
          ">": "&gt;",
          '"': "&quot;",
          "'": "&#39;",
        };
        return map[character];
      });

    const score = (record, terms) => {
      const title = record.title.toLowerCase();
      const description = record.description.toLowerCase();
      const kind = record.kind.toLowerCase();
      const text = (record.text || "").toLowerCase();
      let value = 0;
      for (const term of terms) {
        if (title.includes(term)) value += 8;
        if (kind.includes(term)) value += 3;
        if (description.includes(term)) value += 3;
        if (text.includes(term)) value += 1;
      }
      return value;
    };

    const render = (query) => {
      const terms = query.toLowerCase().trim().split(/\s+/).filter(Boolean);
      results.innerHTML = "";
      if (!terms.length) {
        status.textContent =
          "The index covers every published dossier, index and reference page.";
        return;
      }
      if (!index) {
        status.textContent = "Loading the index…";
        return;
      }
      const matches = index
        .map((record) => ({ record, value: score(record, terms) }))
        .filter((item) => item.value > 0)
        .sort((a, b) => b.value - a.value)
        .slice(0, 20)
        .map((item) => item.record);

      status.textContent =
        matches.length === 0
          ? `No pages found for “${query}”.`
          : `${matches.length} page${matches.length === 1 ? "" : "s"} found for “${query}”.`;

      if (!matches.length) return;

      const fragment = document.createDocumentFragment();
      for (const record of matches) {
        const article = document.createElement("a");
        article.className = "search-result";
        article.href = record.url;
        article.innerHTML = `
          <div class="search-result__media">${
            record.image_url
              ? `<img src="${escapeHtml(record.image_url)}" alt="" loading="lazy" decoding="async">`
              : ""
          }</div>
          <div>
            <span class="search-result__kind">${escapeHtml(record.kind)}</span>
            <h2>${escapeHtml(record.title)}</h2>
            <p>${escapeHtml(record.description)}</p>
          </div>`;
        fragment.appendChild(article);
      }
      results.appendChild(fragment);
    };

    const load = () => {
      if (index || loading) return Promise.resolve();
      loading = true;
      return fetch("/search-index.json")
        .then((response) => {
          if (!response.ok) throw new Error("Search index unavailable");
          return response.json();
        })
        .then((data) => {
          index = data;
          loading = false;
          const query = input.value.trim();
          if (query) render(query);
        })
        .catch(() => {
          loading = false;
          status.textContent =
            "The search index could not be loaded. Browse the craft or place indexes instead.";
        });
    };

    let timer = null;
    input.addEventListener("input", () => {
      window.clearTimeout(timer);
      timer = window.setTimeout(() => {
        const query = input.value.trim();
        const next = query ? `/search/?q=${encodeURIComponent(query)}` : "/search/";
        window.history.replaceState(null, "", next);
        render(query);
      }, 140);
    });

    form.addEventListener("submit", (event) => {
      event.preventDefault();
      const query = input.value.trim();
      window.history.replaceState(
        null,
        "",
        query ? `/search/?q=${encodeURIComponent(query)}` : "/search/"
      );
      render(query);
    });

    const params = new URLSearchParams(window.location.search);
    const initial = params.get("q") || "";
    input.value = initial;
    load().then(() => {
      if (initial) {
        render(initial);
        input.focus({ preventScroll: true });
      }
    });
  }
})();
