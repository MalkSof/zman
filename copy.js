// A button with data-copy copies the text of the element it names.
for (const button of document.querySelectorAll("[data-copy]")) {
  button.addEventListener("click", async () => {
    const source = document.getElementById(button.dataset.copy);
    try {
      await navigator.clipboard.writeText(source.textContent);
      button.classList.add("copied");
      setTimeout(() => button.classList.remove("copied"), 2000);
    } catch {
      // No access to the clipboard: leave the text selected, ready for Ctrl+C.
      getSelection().selectAllChildren(source);
    }
  });
}
