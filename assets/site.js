(function () {
  // Search on the home page
  var input = document.getElementById("search");
  if (input) {
    var cards = Array.prototype.slice.call(document.querySelectorAll("[data-search]"));
    var sections = Array.prototype.slice.call(document.querySelectorAll(".section[data-topic]"));
    var empty = document.getElementById("empty");
    input.addEventListener("input", function () {
      var q = input.value.toLowerCase().replace(/[^a-z0-9ñ ]/g, "").trim();
      var shown = 0;
      cards.forEach(function (c) {
        var hit = !q || c.getAttribute("data-search").indexOf(q) !== -1;
        c.style.display = hit ? "" : "none";
        if (hit) shown++;
      });
      sections.forEach(function (s) {
        var any = s.querySelector("[data-search]:not([style*='none'])");
        s.style.display = any ? "" : "none";
      });
      if (empty) empty.style.display = shown ? "none" : "block";
    });
  }

  // Copy buttons on code blocks
  document.querySelectorAll("article pre").forEach(function (pre) {
    var btn = document.createElement("button");
    btn.className = "copy-btn";
    btn.type = "button";
    btn.textContent = "Kopyahin";
    btn.addEventListener("click", function () {
      var code = pre.querySelector("code");
      navigator.clipboard.writeText((code || pre).innerText).then(function () {
        btn.textContent = "Nakopya!";
        setTimeout(function () { btn.textContent = "Kopyahin"; }, 1500);
      });
    });
    pre.appendChild(btn);
  });

  // Table of contents from h2 headings
  var toc = document.getElementById("toc");
  if (toc) {
    var heads = document.querySelectorAll("article.post h2");
    if (heads.length < 2) { toc.parentNode.style.display = "none"; }
    heads.forEach(function (h, i) {
      if (!h.id) h.id = "s" + (i + 1);
      var li = document.createElement("li");
      var a = document.createElement("a");
      a.href = "#" + h.id;
      a.textContent = h.textContent;
      li.appendChild(a);
      toc.appendChild(li);
    });
  }

  // "Mag-chat" buttons open the chat widget when it is installed
  document.querySelectorAll("[data-open-chat]").forEach(function (el) {
    el.addEventListener("click", function (e) {
      if (window.Tawk_API && typeof window.Tawk_API.maximize === "function") {
        e.preventDefault();
        window.Tawk_API.maximize();
      }
    });
  });
})();
