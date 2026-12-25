const $ = (id) => document.getElementById(id);
const MOODS = ["Sunny", "Calm", "Tender", "Cloudy", "Stormy"];
const key = (d) =>
  d.getFullYear() +
  "-" +
  String(d.getMonth() + 1).padStart(2, "0") +
  "-" +
  String(d.getDate()).padStart(2, "0");
const long = (k) =>
  new Date(k + "T12:00").toLocaleDateString("en-US", {
    weekday: "long",
    month: "long",
    day: "numeric",
    year: "numeric",
  });

let entries = {};
try {
  entries = JSON.parse(localStorage.getItem("moory")) || {};
} catch (e) {}
let current = key(new Date()),
  month = new Date(),
  filter = "All",
  view = "home";
month.setDate(1);

function add(parent, tag, text, cls) {
  const el = document.createElement(tag);
  el.textContent = text;
  if (cls) el.className = cls;
  parent.appendChild(el);
  return el;
}

function save() {
  try {
    localStorage.setItem("moory", JSON.stringify(entries));
  } catch (e) {
    $("status").textContent = "Could not save in this browser";
  }
}

const entry = (k) =>
  entries[k] ||
  (entries[k] = { title: "", text: "", mood: "", fav: false, result: null });

function chips(box, names, active, click) {
  box.textContent = "";
  names.forEach(
    (name) =>
      (add(box, "button", name, name + (name === active ? " on" : "")).onclick =
        () => click(name)),
  );
}

function card(box, k) {
  const e = entries[k],
    el = add(box, "div", "", "entry " + e.mood);
  el.tabIndex = 0;
  add(el, "small", long(k));
  add(el, "h3", e.title || "Untitled day");
  add(el, "div", e.text.slice(0, 90));
  add(el, "small", e.mood);
  el.onclick = () => open(k);
  el.onkeydown = (ev) => {
    if (ev.key === "Enter") open(k);
  };
  const heart = add(el, "button", "", "fav" + (e.fav ? " loved" : ""));
  heart.innerHTML =
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20.5S3.5 15.2 3.5 9.2A4.6 4.6 0 0 1 12 6.7a4.6 4.6 0 0 1 8.5 2.500c0 6-8.500 11.3-8.500 11.3z"/></svg>';
  heart.setAttribute("aria-label", "Favorite");
  heart.setAttribute("aria-pressed", e.fav);
  heart.onclick = (ev) => {
    ev.stopPropagation();
    e.fav = !e.fav;
    save();
    render();
  };
  heart.onkeydown = (ev) => ev.stopPropagation();
}

function show(name) {
  view = name;
  const id = name === "fav" ? "list" : name;
  ["home", "editor", "list", "stickers"].forEach(
    (s) => ($(s).hidden = s !== id),
  );
  document
    .querySelectorAll("[data-view]")
    .forEach((b) => b.classList.toggle("on", b.dataset.view === name));
  render();
}

function showResult(data) {
  const box = $("result");
  box.textContent = "";
  if (!data) return;
  const wrap = add(box, "div", "", "box");
  add(wrap, "h3", "Mood of the day" + (data.day ? ": " + data.day : ""));
  (data.reasons || []).forEach((r) => add(wrap, "p", r.name + ": " + r.reason));
  add(wrap, "p", data.message);
}

function open(k) {
  current = k;
  const e = entries[k] || { title: "", text: "", mood: "", result: null };
  $("title").value = e.title;
  $("text").value = e.text;
  $("editDate").textContent = long(k);
  $("status").textContent = "";
  showResult(e.result);
  show("editor");
}

function setMood(k, mood) {
  entry(k).mood = mood;
  save();
  render();
}

function render() {
  const keys = Object.keys(entries).sort().reverse(),
    today = key(new Date());
  chips($("todayMood"), MOODS, entries[today]?.mood, (m) => setMood(today, m));
  chips($("pick"), MOODS, entries[current]?.mood, (m) => setMood(current, m));
  chips($("filters"), ["All", ...MOODS], filter, (f) => {
    filter = f;
    render();
  });

  $("recent").textContent = "";
  keys.slice(0, 3).forEach((k) => card($("recent"), k));
  if (!keys.length)
    add($("recent"), "p", "Your first little moment will appear here.");

  const query = $("search").value.toLowerCase();
  const found = keys.filter((k) => {
    const e = entries[k];
    return (
      (view !== "fav" || e.fav) &&
      (filter === "All" || e.mood === filter) &&
      (e.title + " " + e.text).toLowerCase().includes(query)
    );
  });
  $("listTitle").textContent =
    view === "fav" ? "Favorite memories" : "Little moments, kept";
  $("entries").textContent = "";
  found.forEach((k) => card($("entries"), k));
  if (!found.length) add($("entries"), "p", "No entries here yet.");

  $("month").textContent = month.toLocaleDateString("en-US", {
    month: "long",
    year: "numeric",
  });
  const cal = $("calendar");
  cal.textContent = "";
  ["M", "T", "W", "T", "F", "S", "S"].forEach((d) => add(cal, "small", d));
  for (let i = 0; i < (month.getDay() + 6) % 7; i++) add(cal, "span", "");
  const days = new Date(month.getFullYear(), month.getMonth() + 1, 0).getDate();
  for (let n = 1; n <= days; n++) {
    const k = key(new Date(month.getFullYear(), month.getMonth(), n));
    add(
      cal,
      "button",
      n,
      k === today ? "now" : entries[k] ? "has" : "",
    ).onclick = () => open(k);
  }

  $("week").textContent = "";
  for (let i = 6; i >= 0; i--) {
    const d = new Date();
    d.setDate(d.getDate() - i);
    const col = add($("week"), "div", "");
    const mood = entries[key(d)]?.mood || "";
    add(col, "span", "", "dot " + mood).title = mood || "No mood";
    add(col, "small", "SMTWTFS"[d.getDay()]);
  }

  const written = keys.filter((k) => entries[k].text.trim()).length;
  $("stickerList").textContent = "";
  [
    ["Mochi", 0],
    ["Cat nap", 5],
    ["Paw pal", 10],
  ].forEach(([name, need]) => {
    const open = written >= need;
    const box = add(
      $("stickerList"),
      "div",
      "",
      "box sticker" + (open ? "" : " locked"),
    );
    const img = add(box, "img", "");
    img.src = "/ui/mochi.png";
    img.alt = name + " sticker";
    add(box, "h3", name);
    add(
      box,
      "small",
      open ? "Unlocked" : "Write " + need + " entries to unlock",
    );
  });
}

function draft() {
  const e = entry(current);
  e.title = $("title").value;
  e.text = $("text").value;
  e.result = null;
  showResult(null);
  save();
  $("status").textContent = "Draft saved";
}

async function finish() {
  const k = current,
    text = $("text").value.trim();
  if (!text) {
    $("status").textContent = "Write something first";
    return;
  }
  draft();
  $("btn").disabled = true;
  $("status").textContent = "Reading your day";
  try {
    const response = await fetch("/api/analyze", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text }),
    });
    if (!response.ok) throw new Error("Server error");
    const data = await response.json();
    const e = entries[k];
    if (e && e.text.trim() === text) {
      e.result = data;
      if (MOODS.includes(data.day)) e.mood = data.day;
      save();
      if (k === current) {
        showResult(data);
        $("status").textContent = "Saved";
      }
    }
    render();
  } catch (error) {
    $("status").textContent =
      "Entry saved, but the mood check failed. Is the server running?";
  }
  $("btn").disabled = false;
}

document
  .querySelectorAll("[data-view]")
  .forEach((b) => (b.onclick = () => show(b.dataset.view)));
$("write").onclick = () => open(key(new Date()));
$("btn").onclick = finish;
$("del").onclick = () => {
  if (!entries[current]) {
    $("status").textContent = "Nothing to delete";
    return;
  }
  if (!confirm("Delete the entry for " + long(current) + "?")) return;
  delete entries[current];
  save();
  show("list");
};
$("title").oninput = draft;
$("text").oninput = draft;
$("search").oninput = render;
$("prev").onclick = () => {
  month.setMonth(month.getMonth() - 1);
  render();
};
$("next").onclick = () => {
  month.setMonth(month.getMonth() + 1);
  render();
};
$("theme").onclick = () => {
  const dark = document.body.classList.toggle("dark");
  $("theme").textContent = dark ? "Daylight mode" : "Midnight mode";
};
document.querySelector(".today").textContent = long(current);
show("home");

const MEOWS = [
  "Psst... write something today!",
  "Meow. How are you feeling?",
  "You did your best today.",
  "Drink some water, please.",
  "Tell me one good thing.",
  "Purr... I am listening.",
  "Small moments matter.",
  "Stretch with me?",
  "I saved you a warm spot.",
  "It is okay to have a cloudy day.",
  "Have you eaten yet?",
  "Proud of you, human.",
];
const cat = $("mochi");
const catBox = document.createElement("div");
catBox.id = "cat";
cat.before(catBox);
["tail", "body"].forEach((part) => {
  const img = add(catBox, "img", "", part);
  img.src = "/ui/cat-" + part + ".png";
  img.alt = "";
});
catBox.appendChild(cat);
cat.hidden = false;
cat.className = "head";
cat.src = "/ui/cat-head.png";
let petting = false;

function say(message) {
  const bubble = $("bubble");
  bubble.textContent = message;
  bubble.classList.remove("pop");
  void bubble.offsetWidth;
  bubble.classList.add("pop");
}

function closeEyes(time) {
  cat.src = "/ui/cat-head-sleep.png";
  clearTimeout(cat.wake);
  cat.wake = setTimeout(() => {
    cat.src = "/ui/cat-head.png";
    petting = false;
  }, time);
}

function blink() {
  if (!petting) closeEyes(Math.random() < 0.2 ? 2000 : 180);
  setTimeout(blink, 2500 + Math.random() * 3500);
}

catBox.onclick = () => {
  petting = true;
  closeEyes(1500);
  say("Purr... that feels nice.");
};

new Image().src = "/ui/cat-head-sleep.png";
setInterval(() => say(MEOWS[Math.floor(Math.random() * MEOWS.length)]), 8000);
blink();
