(() => {
  const filters = document.querySelector(".lesson-filters");
  const lessons = [...document.querySelectorAll(".lesson")];
  const age = filters.querySelector("#lesson-age");
  const level = filters.querySelector("#lesson-level");
  const de = document.documentElement.lang === "de";
  function update() {
    let count = 0;
    for (const lesson of lessons) {
      const match = (!age.value || (+age.value >= +lesson.dataset.min && +age.value <= +lesson.dataset.max))
        && (!level.value || level.value === lesson.dataset.level);
      lesson.hidden = !match;
      if (match) count++;
    }
    filters.querySelector("[role=status]").textContent = count
      ? (de ? `${count} von ${lessons.length} Aufgaben` : `${count} of ${lessons.length} activities`)
      : (de ? "Keine Treffer. Ändert Alter oder Stufe." : "No matches. Try another age or level.");
  }
  function reset() {
    age.value = level.value = "";
    update();
  }
  function revealTarget() {
    const target = lessons.find(item => "#" + item.id === location.hash);
    if (target && target.hidden) {
      reset();
      target.scrollIntoView();
    }
  }
  filters.hidden = false;
  filters.addEventListener("change", update);
  filters.querySelector("button").addEventListener("click", reset);
  window.addEventListener("hashchange", revealTarget);
  update();
  revealTarget();
})();
