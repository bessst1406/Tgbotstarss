const tg = window.Telegram?.WebApp;
tg?.ready();
tg?.expand();
document.querySelectorAll(".tile").forEach(tile => {
  tile.addEventListener("click", () => {
    tg?.showAlert?.(tile.dataset.name + ": раздел пока находится в разработке.");
  });
});
