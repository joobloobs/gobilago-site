// The question on the home page: find a country on the map, or name the one that is lit. Texts come from the page.
const card = document.querySelector(".card"), words = JSON.parse(card.dataset.words), part = (id) => card.querySelector("#" + id);
const title = card.querySelector(".ask b"), note = card.querySelector(".ask span"), row = card.querySelector(".answer");
const asked = [["ken", "locate"], ["mdg", "name"], ["gha", "locate"], ["egy", "name"], ["nam", "locate"], ["dza", "name"], ["sen", "locate"], ["eth", "name"]];
let turn = 0, open = true;
const plain = (text) => text.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[^a-z]/g, "");
const say = (text, id, other) => text.replace("{a}", words.names[id]).replace("{b}", words.names[other] ?? "");

function button(text, does, plainLook) {
  const made = document.createElement("button");
  made.textContent = text; made.type = "button"; made.onclick = does; if (plainLook) made.className = "plain";
  return made;
}
function end(text, id, isFound) {
  open = false; part(id).classList.add("found"); title.textContent = words.names[id]; note.textContent = text; card.classList.remove("locate");
  const next = button(words.next, () => { turn += 1; ask(true); }); row.replaceChildren(next); next.focus({ preventScroll: true });
}
function ask(isMoved) {
  const [id, kind] = asked[turn % asked.length]; open = true;
  card.querySelectorAll("path").forEach((p) => p.classList.remove("found", "missed")); card.classList.toggle("locate", kind === "locate");
  const show = button(words.show, () => end(words.shown, id), true);
  if (kind === "locate") { title.textContent = say(words.where, id); note.textContent = words.touch; row.replaceChildren(show); return; }
  part(id).classList.add("found"); title.textContent = words.which; note.textContent = words.type;
  const field = Object.assign(document.createElement("input"), { autocomplete: "off", spellcheck: false }); field.setAttribute("aria-label", words.which);
  const check = () => { if (!open || !field.value.trim()) return;
    if (plain(field.value) === plain(words.names[id])) end(words.right, id); else { note.textContent = words.no; field.select(); } };
  field.onkeydown = (e) => { if (e.key === "Enter") check(); };
  row.replaceChildren(field, button(words.check, check), show); if (isMoved) field.focus({ preventScroll: true });
}
card.querySelector("svg").addEventListener("click", (e) => {
  const [id, kind] = asked[turn % asked.length], hit = e.target.closest("path")?.id;
  if (!open || kind !== "locate" || !hit) return;
  if (hit === id) return end(words.right, id);
  part(hit).classList.add("missed"); end(say(words.wrong, id, hit), id);
});
ask(false);
