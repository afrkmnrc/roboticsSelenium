const button = document.querySelector("#run-check");
const input = document.querySelector("#name");
const statusText = document.querySelector("#status");
const result = document.querySelector("#result");

button.addEventListener("click", () => {
  const name = input.value.trim() || "anonymous operator";
  statusText.textContent = "Check complete.";
  result.textContent = `Selenium reached the page for ${name}.`;
});

