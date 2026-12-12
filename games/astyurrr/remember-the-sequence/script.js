const cells = document.querySelectorAll("td");
const SEQUENCE_LENGTH = 5;
const COUNTDOWN_SECONDS = 10;
const STEP_TIME = 3000;
const LIGHT_TIME = 1000;

document.body.style.flexDirection = "column";
const message = document.createElement("h2");
message.style.fontFamily = "Arial, sans-serif";
message.style.fontSize = "20px";
message.style.fontWeight = "bold";
document.body.appendChild(message);

const playAgainBtn = document.createElement("button");
playAgainBtn.id = "play-again";
playAgainBtn.type = "button";
playAgainBtn.textContent = "Play Again";
playAgainBtn.hidden = true;
document.body.appendChild(playAgainBtn);

let sequence = [];
let step = 0;
let canClick = false;
let countdownInterval = null;
let stepTimeout = null;
let nextStepTimeout = null;

function clearTimers() {
  if (countdownInterval !== null) {
    clearInterval(countdownInterval);
    countdownInterval = null;
  }
  if (stepTimeout !== null) {
    clearTimeout(stepTimeout);
    stepTimeout = null;
  }
  if (nextStepTimeout !== null) {
    clearTimeout(nextStepTimeout);
    nextStepTimeout = null;
  }
}

function resetBoard() {
  cells.forEach((cell) => {
    cell.style.backgroundColor = "";
    cell.style.color = "";
  });
}

function formatCountdownMessage(seconds) {
  return `Get ready in ${seconds} ${seconds === 1 ? "second" : "seconds"}...`;
}

function generateSequence() {
  const idx = [0, 1, 2, 3, 4, 5, 6, 7, 8];
  for (let i = idx.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [idx[i], idx[j]] = [idx[j], idx[i]];
  }
  return idx.slice(0, SEQUENCE_LENGTH);
}

function showStep(i) {
  if (i >= sequence.length) {
    canClick = true;
    message.textContent = "Your turn.";
    return;
  }
  const cell = cells[sequence[i]];
  cell.style.backgroundColor = "red";

  stepTimeout = setTimeout(() => {
    stepTimeout = null;
    cell.style.backgroundColor = "white";
    nextStepTimeout = setTimeout(() => {
      nextStepTimeout = null;
      showStep(i + 1);
    }, STEP_TIME - LIGHT_TIME);
  }, LIGHT_TIME);
}

function setAll(color) {
  cells.forEach((c) => {
    c.style.backgroundColor = color;
    c.style.color = "white";
  });
}

function lose() {
  clearTimers();
  canClick = false;
  setAll("red");
  //loserrr
  message.textContent = "You lost!";
  playAgainBtn.hidden = false;
}

function win() {
  clearTimers();
  canClick = false;
  setAll("blue");
  //won w'sss in the chattt
  message.textContent = "You won!";
  playAgainBtn.hidden = false;
}

function startGame() {
  clearTimers();
  sequence = [];
  step = 0;
  canClick = false;
  playAgainBtn.hidden = true;
  resetBoard();

  let remaining = COUNTDOWN_SECONDS;
  message.textContent = formatCountdownMessage(remaining);

  countdownInterval = setInterval(() => {
    remaining--;
    if (remaining > 0) {
      message.textContent = formatCountdownMessage(remaining);
    } else {
      clearInterval(countdownInterval);
      countdownInterval = null;
      sequence = generateSequence();
      message.textContent = "watch sequence...";
      showStep(0);
    }
  }, 1000);
}

cells.forEach((cell, index) => {
  cell.style.cursor = "pointer";
  cell.addEventListener("click", () => {
    if (!canClick) return;

    if (index === sequence[step]) {
      //good
      cell.style.backgroundColor = "blue";
      cell.style.color = "white";
      step++;
      if (step === sequence.length) win();
    } else {
      //(did it bad)
      lose();
    }
  });
});

playAgainBtn.addEventListener("click", startGame);

startGame();
