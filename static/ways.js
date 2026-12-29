// The five ways to answer, one after the other. CSS plays each one; this only says whose turn it is.
const ways = document.querySelector(".ways"), cards = [...ways.querySelectorAll(".way")], names = [...ways.querySelectorAll(".turns button")];
const hold = ways.querySelector(".hold");
let now = 0, isHeld = false, isSeen = false;

function show(next) {
  const last = cards[now]; now = next % cards.length;
  cards.forEach((card, i) => { card.classList.toggle("on", i === now); card.classList.remove("gone"); });
  // To the right, as in the app when an answer is right.
  if (last !== cards[now]) last.classList.add("gone");
  names.forEach((name, i) => name.setAttribute("aria-current", i === now));
}
const settle = () => ways.classList.toggle("still", isHeld || !isSeen);
names.forEach((name, i) => { name.onclick = () => show(i); });
hold.onclick = () => { isHeld = !isHeld; hold.setAttribute("aria-label", isHeld ? hold.dataset.play : hold.dataset.pause); hold.classList.toggle("held", isHeld); settle(); };
// The line above a name fills while its question is shown, and its end calls the next.
ways.addEventListener("animationend", (e) => { if (e.animationName === "turn") show(now + 1); });
new IntersectionObserver(([seen]) => { isSeen = seen.isIntersecting; settle(); }, { threshold: 0.4 }).observe(ways);
settle(); show(0);
