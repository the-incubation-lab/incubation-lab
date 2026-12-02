/* Incubation Lab premium layer: typing titles, reveal, summaries, PDF note, mobile blocks */
(function () {
  var sc = document.currentScript, base = sc ? sc.src.replace(/assets\/premium\.js.*$/, "") : "/";
  var calm = function () { return document.documentElement.getAttribute("data-reduced-motion") === "on" || (window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches); };
  var lang = function () { return document.documentElement.lang === "es" ? "es" : "en"; };
  var T = function (en, es) { return lang() === "es" ? es : en; };

  /* typing titles: types once when a heading scrolls into view */
  function textNodes(el) { var w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, null), a = [], n; while ((n = w.nextNode())) if (n.nodeValue.trim() && !n.parentElement.closest('[hidden]')) a.push(n); return a; }
  function typeIn(el) {
    if (el.__typed || calm()) return; el.__typed = true;
    var nodes = textNodes(el); if (!nodes.length) return;
    var full = nodes.map(function (n) { return n.nodeValue; }), total = full.join("").length;
    el.setAttribute("aria-label", full.join(""));
    el.style.minHeight = el.offsetHeight + "px";
    nodes.forEach(function (n) { n.nodeValue = ""; });
    el.classList.add("pm-caret");
    var i = 0, step = Math.max(1, Math.round(total / 40));
    var iv = setInterval(function () {
      i = Math.min(total, i + step); var left = i;
      nodes.forEach(function (n, k) { var t = full[k]; var c = Math.max(0, Math.min(t.length, left)); n.nodeValue = t.slice(0, c); left -= t.length; });
      if (i >= total) { clearInterval(iv); el.classList.remove("pm-caret"); el.style.minHeight = ""; }
    }, 22);
  }
  var io = "IntersectionObserver" in window ? new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (!e.isIntersecting) return; var el = e.target; io.unobserve(el); if (el.matches("h1")) typeIn(el); else el.classList.add("pm-in"); });
  }, { threshold: .25 }) : null;

  function clampCards() {
    document.querySelectorAll(".olp-card p, .olp-sub").forEach(function (p) {
      if (p.__c || p.closest("a.olp-tile") || p.textContent.length < 170 || p.offsetParent === null) return;
      p.classList.add("pm-clamp");
      if (p.scrollHeight <= p.clientHeight + 2) { p.classList.remove("pm-clamp"); p.__c = true; return; }
      p.__c = true;
      var b = document.createElement("button"); b.type = "button"; b.className = "pm-more"; b.textContent = T("More", "Más");
      b.addEventListener("click", function () { var open = p.classList.toggle("pm-clamp"); b.textContent = open ? T("More", "Más") : T("Less", "Menos"); });
      p.after(b);
    });
  }
  function pdfNote() {
    var hero = document.querySelector(".olp-hero"); if (!hero || document.querySelector(".pm-pdf") || !/\/courses\/our-living-planet\/(concept|syllabus|project|laboratory)\//.test(location.pathname)) return;
    var a = hero.querySelector('a[href$=".pdf"], a[download]') ? null : document.querySelector('a[href$=".pdf"]'), n = document.createElement("div"); n.className = "pm-pdf";
    var ic = '<svg viewBox="0 0 32 32" aria-hidden="true"><rect x="5" y="3" width="22" height="26" rx="4" fill="#fff" stroke="#c9453b" stroke-width="2.5"/><path d="M10 12h12M10 17h12M10 22h7" stroke="#c9453b" stroke-width="2.5" stroke-linecap="round"/></svg>';
    n.innerHTML = ic + "<span>" + T("Summary view. The PDF has the full detail.", "Vista resumida. El PDF tiene todo el detalle.") + "</span>" + (a ? '<a href="' + a.getAttribute("href") + '" target="_blank" rel="noopener">' + T("Open the PDF", "Abrir el PDF") + "</a>" : "");
    hero.after(n);
  }
  function mobileNav() {
    if (!/\/courses\/our-living-planet\//.test(location.pathname) || document.querySelector(".pm-nav")) return;
    var p = location.pathname, R = base + "courses/our-living-planet/";
    var I = {
      concept: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c-3 3-3 15 0 18M12 3c3 3 3 15 0 18"/></svg>',
      syllabus: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><rect x="5" y="3" width="14" height="18" rx="3"/><path d="M9 8h6M9 12h6M9 16h3"/></svg>',
      project: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 21V4M6 5h12l-3 4 3 4H6"/></svg>',
      laboratory: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 2 3h10a2 2 0 0 0 2-3l-5-9V3"/></svg>'
    };
    var L = [["concept", T("Concept", "Concepto")], ["syllabus", T("Syllabus", "Programa")], ["project", T("Project", "Proyecto")], ["laboratory", T("Lab", "Lab")]];
    var nav = document.createElement("nav"); nav.className = "pm-nav"; nav.setAttribute("aria-label", T("Course blocks", "Bloques del curso"));
    nav.innerHTML = L.map(function (x) { return '<a href="' + R + x[0] + '/"' + (p.indexOf("/" + x[0] + "/") > -1 ? ' aria-current="page"' : "") + ">" + I[x[0]] + "<span>" + x[1] + "</span></a>"; }).join("");
    document.body.appendChild(nav);
  }
  function init() {
    pdfNote(); clampCards(); mobileNav();
    if (io) {
      document.querySelectorAll("h1").forEach(function (h) { if (!h.closest(".sl-lab, .site-head")) io.observe(h); });
      document.querySelectorAll(".olp-card,.olp-proj,.olp-seq,.olp-stat,.tile,.olp-detail").forEach(function (c) { c.classList.add("pm-rv"); io.observe(c); });
    }
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
  new MutationObserver(function () { clearTimeout(init.t); init.t = setTimeout(function () { clampCards(); if (io) document.querySelectorAll(".olp-card:not(.pm-rv),.tile:not(.pm-rv)").forEach(function (c) { c.classList.add("pm-rv"); io.observe(c); }); }, 150); }).observe(document.body, { childList: true, subtree: true });
})();

/* real photos: licence-checked public-domain images from Wikimedia Commons */
(function(){
  var sc=document.currentScript,base=sc?sc.src.replace(/assets\/premium\.js.*$/,""):"/";
  var P={
    land:{img:"land-mountain",en:"Land",es:"Tierra",by:"Olympic National Park (NPS)",pg:"Glaciers_sunny_day_snow_mountains_science_NPS_photo_2011_(17288368256).jpg"},
    fresh:{img:"fresh-lake",en:"Freshwater",es:"Agua dulce",by:"BLM Oregon & Washington",pg:"Dawn_at_Muddy_Lake,_New_River_ACEC_(15700774801).jpg"},
    ocean:{img:"ocean-reef",en:"Ocean",es:"Océano",by:"Jim E. Maragos, US Fish and Wildlife Service",pg:"Colorful_underwater_landscape_of_a_coral_reef.jpg"},
    people:{img:"people-solar",en:"Planet and People",es:"Planeta y personas",by:"Dennis Schroeder, NREL",pg:"Solar_panels_in_the_desert.jpg"}
  };
  var L=function(){return document.documentElement.lang==="es"?"es":"en"};
  function src(k){return base+"assets/photos/"+P[k].img+".jpg"}
  function cap(k){var p=P[k];return '<figcaption><b>'+p[L()]+'</b><small>Photo: '+p.by+' · public domain · <a href="https://commons.wikimedia.org/wiki/File:'+p.pg+'" target="_blank" rel="noopener">Wikimedia Commons</a></small></figcaption>'}
  function banner(k){var f=document.createElement("figure");f.className="pm-photo";f.innerHTML='<img src="'+src(k)+'" alt="" loading="lazy">'+cap(k);return f}
  function strip(){var d=document.createElement("div");d.className="pm-strip";["land","fresh","ocean","people"].forEach(function(k){var f=document.createElement("figure");f.innerHTML='<img src="'+src(k)+'" alt="" loading="lazy"><figcaption><b>'+P[k][L()]+'</b></figcaption>';d.appendChild(f)});return d}
  function go(){
    var p=location.pathname,rel=p.replace(base.replace(/^https?:\/\/[^/]+/,""),"");
    if(document.querySelector(".pm-photo,.pm-strip"))return;
    var hero=document.querySelector(".olp-hero"),after=document.querySelector(".pm-pdf")||hero;
    if(rel===""||rel==="index.html")return;
    var m=rel.match(/^courses\/our-living-planet\/(concept|syllabus|project|laboratory)\/(?:term-(\d))?/);
    if(rel==="courses/our-living-planet/"||rel==="courses/our-living-planet/index.html"){if(hero)hero.after(strip());return}
    if(!m||!after)return;
    var k={concept:"land",syllabus:"fresh",project:"people",laboratory:"ocean"}[m[1]];
    if(m[2])k={1:"land",2:"fresh",3:"ocean",4:"people"}[m[2]];
    after.after(banner(k));
  }
  if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",go);else go();
})();
