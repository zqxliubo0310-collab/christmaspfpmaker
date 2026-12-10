/* christmaspfpmaker — the maker (single + matching pair) */
(function () {
  "use strict";
  var card = document.getElementById("makerCard");
  if (!card) return;

  var stagewrap = document.getElementById("stagewrap");
  var canvases = [document.getElementById("canvas"), document.getElementById("canvas2")];
  var optsBox = document.getElementById("opts");
  var circle = document.getElementById("circlePreview");
  var sampleTags = document.querySelectorAll(".sample-tag");
  var uploadLabel = document.getElementById("upload-label");
  var nameInput = document.getElementById("name");
  var useName = document.getElementById("useName");
  var scale = document.getElementById("scale"), scaleOut = document.getElementById("scaleOut");
  var rot = document.getElementById("rot"), rotOut = document.getElementById("rotOut");
  var pairToggle = document.getElementById("pairMode");
  var photoTabs = document.getElementById("photoTabs");
  var uploadInput = document.getElementById("file");

  var state = { tab: "hats", hat: "hat-santa", frame: "", tx: 200, ty: 40, scale: 1, rot: 0, name: "", pair: false, active: 1 };
  var photos = { 1: null, 2: null };

  var CATALOG = {
    hats: [
      { id: "hat-santa", name: "Santa", w: 400, h: 300 },
      { id: "hat-elf", name: "Elf", w: 400, h: 300 },
      { id: "antlers", name: "Antlers", w: 400, h: 300 },
      { id: "beard", name: "Beard", w: 400, h: 300 }
    ],
    frames: [
      { id: "frame-wreath", name: "Wreath", w: 800, h: 800 },
      { id: "frame-lights", name: "Lights", w: 800, h: 800 },
      { id: "frame-candy", name: "Candy", w: 800, h: 800 }
    ],
    extras: [
      { id: "snow", name: "Snow", w: 400, h: 300 },
      { id: "sparkle", name: "Sparkle", w: 400, h: 300 }
    ]
  };
  var DEFAULT_POS = {
    "hat-santa": [200, 40], "hat-elf": [200, 36], "antlers": [200, 20], "beard": [200, 250],
    "snow": [200, 60], "sparkle": [200, 80]
  };
  var STYLE_PRESETS = {
    cute: { hat: "hat-santa", frame: "", name: "" },
    cat: { hat: "hat-santa", frame: "", name: "Meowy Christmas" },
    anime: { hat: "hat-elf", frame: "", name: "" },
    discord: { hat: "hat-santa", frame: "frame-candy", name: "" },
    aesthetic: { hat: "", frame: "frame-wreath", name: "Merry & Bright" },
    funny: { hat: "antlers", frame: "", name: "Naughty list", scale: 1.5 },
    pair: { pair: true }
  };

  function thumb(symbol, w, h) {
    return '<svg viewBox="0 0 ' + w + " " + h + '" preserveAspectRatio="xMidYMid meet">' +
      '<use href="#' + symbol + '" width="' + w + '" height="' + h + '"/></svg>';
  }

  function buildOptions() {
    var list = CATALOG[state.tab], html = "";
    list.forEach(function (item) {
      var active = (state.tab === "frames") ? (state.frame === item.id) : (state.hat === item.id);
      html += '<button type="button" class="opt' + (active ? " on" : "") + '" data-id="' + item.id + '" aria-label="' + item.name + '">' +
        thumb(item.id, 100, item.id.indexOf("frame") === 0 ? 100 : 75) +
        '<span class="nm">' + item.name + "</span></button>";
    });
    var anyNone = (state.tab === "frames") ? !state.frame : !state.hat;
    html += '<button type="button" class="opt none' + (anyNone ? " on" : "") + '" data-id="">None</button>';
    optsBox.innerHTML = html;
    Array.prototype.forEach.call(optsBox.querySelectorAll(".opt"), function (btn) {
      btn.addEventListener("click", function () {
        var id = btn.getAttribute("data-id");
        if (state.tab === "frames") { state.frame = id; }
        else {
          state.hat = id;
          if (DEFAULT_POS[id]) { state.tx = DEFAULT_POS[id][0]; state.ty = DEFAULT_POS[id][1]; }
        }
        buildOptions();
        render();
      });
    });
  }

  function renderCanvas(svg, index) {
    var photoImg = svg.querySelector(".photo");
    var fake = svg.querySelector(".fake");
    var frameLayer = svg.querySelector(".frame-layer");
    var sticker = svg.querySelector(".sticker-layer");
    var inner = svg.querySelector(".sticker-inner");
    var use = svg.querySelector(".sticker-use");
    var ribbon = svg.querySelector(".ribbon-layer");
    var ribbonText = svg.querySelector(".ribbon-text");

    var src = photos[index];
    if (src) {
      photoImg.setAttribute("href", src);
      photoImg.style.display = "";
      fake.style.display = "none";
    } else {
      photoImg.style.display = "none";
      fake.style.display = "";
    }

    if (state.frame) {
      frameLayer.innerHTML = '<use href="#' + state.frame + '" width="800" height="800"/>';
    } else { frameLayer.innerHTML = ""; }

    if (state.hat) {
      sticker.style.display = "";
      use.setAttribute("href", "#" + state.hat);
      var mirror = (state.pair && index === 2) ? "translate(800 0) scale(-1 1) " : "";
      sticker.setAttribute("transform", mirror + "translate(" + state.tx + " " + state.ty + ")");
      inner.setAttribute("transform", "rotate(" + state.rot + " 200 150) scale(" + state.scale + ")");
    } else { sticker.style.display = "none"; }

    ribbon.style.display = state.name ? "" : "none";
    ribbonText.textContent = state.name;
  }

  function render() {
    renderCanvas(canvases[0], 1);
    if (canvases[1]) renderCanvas(canvases[1], 2);
    if (circle) {
      circle.innerHTML = '<svg viewBox="0 0 800 800" xmlns="http://www.w3.org/2000/svg">' + canvases[0].innerHTML + "</svg>";
    }
  }

  /* drag */
  var drag = null;
  canvases.forEach(function (svg, i) {
    svg.addEventListener("pointerdown", function (e) {
      if (!state.hat) return;
      var target = e.target.closest ? e.target.closest(".sticker-layer") : null;
      if (!target) return;
      var pt = svg.createSVGPoint(); pt.x = e.clientX; pt.y = e.clientY;
      var m = svg.getScreenCTM(); if (!m) return;
      var p = pt.matrixTransform(m.inverse());
      drag = { x: p.x, y: p.y, tx: state.tx, ty: state.ty, svg: svg, index: i + 1 };
      e.preventDefault();
    });
  });
  document.addEventListener("pointermove", function (e) {
    if (!drag) return;
    var pt = drag.svg.createSVGPoint(); pt.x = e.clientX; pt.y = e.clientY;
    var m = drag.svg.getScreenCTM(); if (!m) return;
    var p = pt.matrixTransform(m.inverse());
    var dx = p.x - drag.x, dy = p.y - drag.y;
    if (drag.index === 2) dx = -dx;
    state.tx = Math.round(drag.tx + dx);
    state.ty = Math.round(drag.ty + dy);
    render();
  });
  document.addEventListener("pointerup", function () { drag = null; });

  /* tabs */
  Array.prototype.forEach.call(document.querySelectorAll(".tab"), function (tab) {
    tab.addEventListener("click", function () {
      state.tab = tab.getAttribute("data-tab");
      Array.prototype.forEach.call(document.querySelectorAll(".tab"), function (t) {
        t.classList.toggle("on", t === tab);
        t.setAttribute("aria-selected", t === tab ? "true" : "false");
      });
      buildOptions();
    });
  });

  scale.addEventListener("input", function () {
    state.scale = scale.value / 100; scaleOut.textContent = scale.value + "%"; render();
  });
  rot.addEventListener("input", function () {
    state.rot = parseInt(rot.value, 10); rotOut.textContent = state.rot + "\u00b0"; render();
  });

  function syncName() {
    state.name = useName.checked ? (nameInput.value.trim() || "Merry Christmas") : "";
    render();
  }
  nameInput.addEventListener("input", syncName);
  useName.addEventListener("change", syncName);

  /* pair mode */
  function setPair(on) {
    state.pair = on;
    card.classList.toggle("pair", on);
    if (pairToggle) pairToggle.checked = on;
    if (photoTabs) photoTabs.classList.toggle("on", on);
    uploadLabel.textContent = on ? (state.active === 1 ? "Photo 1 — upload" : "Photo 2 — upload") : "Upload a photo";
    render();
  }
  if (pairToggle) pairToggle.addEventListener("change", function () { setPair(pairToggle.checked); });
  Array.prototype.forEach.call(document.querySelectorAll("[data-photo]"), function (b) {
    b.addEventListener("click", function () {
      state.active = parseInt(b.getAttribute("data-photo"), 10);
      Array.prototype.forEach.call(document.querySelectorAll("[data-photo]"), function (x) {
        x.classList.toggle("on", x === b);
      });
      uploadLabel.textContent = "Photo " + state.active + " \u2014 upload";
    });
  });

  /* tools */
  var ringBtn = document.getElementById("tRing");
  if (ringBtn) ringBtn.addEventListener("click", function () { stagewrap.classList.toggle("show-ring"); });
  var resetBtn = document.getElementById("tReset");
  if (resetBtn) resetBtn.addEventListener("click", function () {
    state.tx = 200; state.ty = 40; state.scale = 1; state.rot = 0;
    scale.value = 100; scaleOut.textContent = "100%"; rot.value = 0; rotOut.textContent = "0\u00b0";
    render();
  });

  /* upload */
  uploadInput.addEventListener("change", function () {
    var f = uploadInput.files && uploadInput.files[0]; if (!f) return;
    var reader = new FileReader();
    reader.onload = function () {
      photos[state.active] = String(reader.result);
      sampleTags.forEach(function (t, i) {
        if ((i === 0 && state.active === 1) || (i === 1 && state.active === 2)) t.style.display = "none";
      });
      uploadLabel.textContent = "Photo " + state.active + " loaded \u2014 swap it";
      render();
    };
    reader.readAsDataURL(f);
    uploadInput.value = "";
  });

  /* export */
  function serialize(svg) {
    var clone = svg.cloneNode(true);
    var photo = clone.querySelector(".photo");
    if (photo && photo.style.display === "none") photo.remove();
    var fake = clone.querySelector(".fake");
    if (fake && fake.style.display === "none") fake.remove();
    clone.setAttribute("xmlns", "http://www.w3.org/2000/svg");
    var defs = document.querySelector("#symbols defs");
    var xml = '<?xml version="1.0" encoding="UTF-8"?>\n' + new XMLSerializer().serializeToString(clone);
    if (defs && xml.indexOf("<defs") === -1) {
      xml = xml.replace(/(<svg[^>]*>)/, "$1" + defs.outerHTML);
    }
    return xml;
  }

  function download(blob, name) {
    var a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = name;
    document.body.appendChild(a); a.click(); document.body.removeChild(a);
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 4000);
  }

  function svgToPng(svgString, size, name) {
    var blob = new Blob([svgString], { type: "image/svg+xml;charset=utf-8" });
    var url = URL.createObjectURL(blob);
    var img = new Image();
    img.onload = function () {
      var c = document.createElement("canvas");
      c.width = size; c.height = size;
      c.getContext("2d").drawImage(img, 0, 0, size, size);
      URL.revokeObjectURL(url);
      c.toBlob(function (b) { download(b, name); }, "image/png");
    };
    img.onerror = function () { URL.revokeObjectURL(url); };
    img.src = url;
  }

  var dlPfp = document.getElementById("dlPfp");
  if (dlPfp) dlPfp.addEventListener("click", function () {
    if (state.pair) {
      svgToPng(serialize(canvases[0]), 1024, "christmas-pfp-photo-1.png");
      setTimeout(function () { svgToPng(serialize(canvases[1]), 1024, "christmas-pfp-photo-2.png"); }, 350);
    } else {
      svgToPng(serialize(canvases[0]), 1024, "christmas-pfp-1024.png");
    }
  });

  var dlHat = document.getElementById("dlHat");
  if (dlHat) dlHat.addEventListener("click", function () {
    var id = state.hat || "hat-santa";
    var symbol = document.querySelector("#" + id);
    var defs = symbol ? "<defs>" + symbol.outerHTML + "</defs>" : "";
    var str = '<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" viewBox="-30 -20 460 340" width="920" height="680">' +
      defs + '<use href="#' + id + '" width="400" height="300"/></svg>';
    svgToPng(str, 920, id + "-transparent.png");
  });

  var dlSvg = document.getElementById("dlSvg");
  if (dlSvg) dlSvg.addEventListener("click", function () {
    download(new Blob([serialize(canvases[0])], { type: "image/svg+xml;charset=utf-8" }), "christmas-pfp.svg");
  });

  /* URL presets: ?style=cute&pair=1&name=... */
  var params = new URLSearchParams(location.search);
  var style = params.get("style");
  if (style && STYLE_PRESETS[style]) {
    var p = STYLE_PRESETS[style];
    if (p.hat !== undefined) state.hat = p.hat;
    if (p.frame !== undefined) state.frame = p.frame;
    if (p.name) { state.name = p.name; nameInput.value = p.name; useName.checked = true; }
    if (p.scale) { state.scale = p.scale; scale.value = Math.round(p.scale * 100); scaleOut.textContent = scale.value + "%"; }
    if (p.pair) setPair(true);
  }
  if (params.get("pair") === "1") setPair(true);
  if (params.get("name") && !style) {
    state.name = params.get("name"); nameInput.value = state.name; useName.checked = true;
  }

  buildOptions();
  render();
})();
