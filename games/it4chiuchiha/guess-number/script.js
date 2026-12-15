const input = document.getElementById("guess");
const msg = document.getElementById("msg");
const num = document.getElementById("num");
const checkbtn = document.getElementById("checkbtn");
const reset = document.getElementById("reset");

let secretNum = Math.floor(Math.random() * 100) + 1;

function showInvalid(message) {
  msg.textContent = message;
  msg.style.color = "red";
  input.focus();
}

function checkGuess() {
  const rawValue = input.value.trim();

  if (rawValue === "") {
    showInvalid("Please enter a number.");
    return;
  }

  const val = Number(rawValue);

  if (Number.isNaN(val) || !Number.isInteger(val)) {
    showInvalid("Please enter a valid number.");
    return;
  }

  if (val < 1 || val > 100) {
    showInvalid("Please enter a number between 1 and 100.");
    return;
  }

  if (val === secretNum) {
    msg.textContent = "Correct! You guessed the number!";
    msg.style.color = "green";
    num.textContent = secretNum;
    checkbtn.disabled = true;
  } else if (val > secretNum) {
    msg.textContent = "Too high! Try a lower number.";
    msg.style.color = "orange";
  } else {
    msg.textContent = "Too low! Try a higher number.";
    msg.style.color = "orange";
  }
}

function resetGame() {
  secretNum = Math.floor(Math.random() * 100) + 1;
  input.value = "";
  msg.textContent = "Start guessing...";
  msg.style.color = "#e5e5ff";
  num.textContent = "?";
  checkbtn.disabled = false;
  input.focus();
}

checkbtn.addEventListener("click", checkGuess);
reset.addEventListener("click", resetGame);
