(function () {
  var ENDPOINT = "https://formsubmit.co/ajax/musicdraftpick@gmail.com";
  var form = document.getElementById("audition-form");
  if (!form) return;
  var steps = [0, 1, 2].map(function (i) { return form.querySelector('.aud-step[data-step="' + i + '"]'); });
  var sending = form.querySelector('.aud-step[data-step="sending"]');
  var bar = document.getElementById("aud-progress-bar");
  var count = document.getElementById("aud-step-count");
  var email = document.getElementById("aud-email");
  var handle = document.getElementById("aud-handle");
  var confirmCard = document.getElementById("aud-confirm");
  var detail = document.getElementById("aud-confirm-detail");
  var current = 0;
  var busy = false;
  var perform = "";

  function show(i) {
    steps.forEach(function (s, k) {
      var on = k === i;
      s.hidden = !on;
      s.classList.toggle("is-active", on);
    });
    sending.hidden = true;
    current = i;
    bar.style.width = Math.round(((i + 1) / 3) * 100) + "%";
    count.textContent = "Step " + (i + 1) + " of 3";
    var input = steps[i].querySelector("input:not(.aud-honey)");
    var btn = steps[i].querySelector(".aud-choice");
    setTimeout(function () { (input || btn) && (input || btn).focus({ preventScroll: true }); }, 60);
  }

  function err(i, msg) {
    document.getElementById("aud-error-" + i).textContent = msg || "";
  }

  function validEmail(v) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v); }
  function cleanHandle(v) { return v.trim().replace(/^@+/, "").replace(/\s+/g, ""); }

  function next() {
    if (current === 0) {
      var v = email.value.trim();
      if (!validEmail(v)) { err(0, "Please enter a valid email address."); email.focus(); return; }
      err(0, ""); show(1);
    } else if (current === 1) {
      var h = cleanHandle(handle.value);
      if (!h || !/^[A-Za-z0-9._]{1,40}$/.test(h)) { err(1, "Please enter your @handle (letters, numbers, dots or underscores)."); handle.focus(); return; }
      handle.value = h;
      err(1, ""); show(2);
    }
  }

  function submit(choice) {
    if (busy) return;
    busy = true;
    perform = choice;
    steps[2].hidden = true;
    sending.hidden = false;
    count.textContent = "Submitting";
    var h = "@" + cleanHandle(handle.value);
    var data = {
      email: email.value.trim(),
      social_handle: h,
      performing: perform,
      _subject: "New MusicDraftPick LA Audition Signup",
      _template: "table",
      _captcha: "false",
      _replyto: email.value.trim(),
      _autoresponse: "You're officially on the MusicDraftPick LA Live Auditions list! Bring your own boombox/speaker or go a cappella \u2014 this is your shot. Date & location are TBD. Follow @musicdraftpick on Instagram to audition, and watch your inbox and @musicdraftpick for the official date drop."
    };
    fetch(ENDPOINT, {
      method: "POST",
      headers: { "Content-Type": "application/json", "Accept": "application/json" },
      body: JSON.stringify(data)
    }).then(function (r) {
      return r.json().catch(function () { return {}; }).then(function (j) {
        if (!r.ok || String(j.success) === "false") throw new Error(j.message || "Request failed");
        done();
      });
    }).catch(function () {
      busy = false;
      sending.hidden = true;
      steps[2].hidden = false;
      count.textContent = "Step 3 of 3";
      err(2, "Something went wrong sending your signup. Please tap your choice again to retry.");
    });
  }

  function done() {
    bar.style.width = "100%";
    form.hidden = true;
    detail.textContent = "Signed up as " + email.value.trim() + " (@" + cleanHandle(handle.value) + ") \u2014 " + perform + ".";
    confirmCard.hidden = false;
    confirmCard.focus({ preventScroll: true });
  }

  form.addEventListener("submit", function (e) { e.preventDefault(); if (current < 2) next(); });
  form.querySelectorAll("[data-next]").forEach(function (b) { b.addEventListener("click", next); });
  form.querySelectorAll("[data-back]").forEach(function (b) {
    b.addEventListener("click", function () { if (current > 0) show(current - 1); });
  });
  form.querySelectorAll("[data-perform]").forEach(function (b) {
    b.addEventListener("click", function () { submit(b.getAttribute("data-perform")); });
  });
  form.addEventListener("keydown", function (e) {
    if (e.key === "Enter" && e.target && e.target.tagName === "INPUT" && current < 2) { e.preventDefault(); next(); }
  });
  handle.addEventListener("input", function () { if (handle.value.indexOf("@") === 0) handle.value = handle.value.replace(/^@+/, ""); });
  bar.style.width = "33%";
})();
