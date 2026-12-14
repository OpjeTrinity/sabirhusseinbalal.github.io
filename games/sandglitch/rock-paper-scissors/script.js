"use strict";

// Each choice stores its display details and the choice it beats.
// Rock beats scissors, scissors beats paper, and paper beats rock.
const CHOICES = {
    rock: { label: "Rock", icon: "✊", beats: "scissors" },
    paper: { label: "Paper", icon: "✋", beats: "rock" },
    scissors: { label: "Scissors", icon: "✌", beats: "paper" }
};

const CHOICE_NAMES = Object.keys(CHOICES);
const KEY_TO_CHOICE = {
    r: "rock",
    p: "paper",
    s: "scissors"
};

// The running score for the current visit.
const score = {
    player: 0,
    computer: 0,
    ties: 0
};

// Rounds resolve immediately, so input is only blocked if a future waiting state is added.
let isWaitingForAction = false;

const playerMoveIcon = document.getElementById("player-move");
const playerMoveName = document.getElementById("player-move-name");
const computerMoveIcon = document.getElementById("computer-move");
const computerMoveName = document.getElementById("computer-move-name");
const resultElement = document.getElementById("result");
const playerScoreElement = document.getElementById("player-score");
const computerScoreElement = document.getElementById("computer-score");
const tieScoreElement = document.getElementById("tie-score");
const resetButton = document.getElementById("reset");
const moveButtons = document.querySelectorAll(".move-button");

// Pick one of the three choices with equal probability.
function getComputerChoice() {
    const index = Math.floor(Math.random() * CHOICE_NAMES.length);
    return CHOICE_NAMES[index];
}

// Compare both choices and return "win", "lose" or "tie" from your side.
function getResult(playerChoice, computerChoice) {
    if (playerChoice === computerChoice) {
        return "tie";
    }

    return CHOICES[playerChoice].beats === computerChoice ? "win" : "lose";
}

// Show the chosen hand in one of the panels.
function showChoice(iconElement, nameElement, choice) {
    const move = CHOICES[choice];
    iconElement.textContent = move.icon;
    nameElement.textContent = move.label;
}

// Build a sentence that explains what happened this round.
function describeResult(playerChoice, computerChoice, result) {
    const player = CHOICES[playerChoice];
    const computer = CHOICES[computerChoice];

    if (result === "tie") {
        return `It's a tie! You both picked ${player.label.toLowerCase()}.`;
    }

    if (result === "win") {
        return `You win! ${player.label} beats ${computer.label.toLowerCase()}.`;
    }

    return `Computer wins! ${computer.label} beats ${player.label.toLowerCase()}.`;
}

// Copy the score values into the page.
function updateScoreboard() {
    playerScoreElement.textContent = score.player;
    computerScoreElement.textContent = score.computer;
    tieScoreElement.textContent = score.ties;
}

// Play one round: random computer pick, compare, update score and message.
function playRound(playerChoice) {
    const computerChoice = getComputerChoice();
    const result = getResult(playerChoice, computerChoice);

    if (result === "win") {
        score.player += 1;
    } else if (result === "lose") {
        score.computer += 1;
    } else {
        score.ties += 1;
    }

    showChoice(playerMoveIcon, playerMoveName, playerChoice);
    showChoice(computerMoveIcon, computerMoveName, computerChoice);
    updateScoreboard();

    resultElement.textContent = describeResult(playerChoice, computerChoice, result);
    resultElement.dataset.result = result;
}

// Clear the score and put the board back to its starting state.
function resetScore() {
    score.player = 0;
    score.computer = 0;
    score.ties = 0;
    updateScoreboard();

    playerMoveIcon.textContent = "❔";
    playerMoveName.textContent = "Waiting...";
    computerMoveIcon.textContent = "❔";
    computerMoveName.textContent = "Waiting...";

    resultElement.textContent = "Choose rock, paper or scissors to start.";
    delete resultElement.dataset.result;
}

// Play a round when the player presses R, P or S.
function handleKeyboardChoice(event) {
    if (isWaitingForAction || event.repeat) {
        return;
    }

    // Ignore shortcuts while typing in an editable field.
    const target = event.target;
    const isEditableTarget = target instanceof HTMLElement && (
        target.isContentEditable ||
        target.tagName === "INPUT" ||
        target.tagName === "TEXTAREA" ||
        target.tagName === "SELECT"
    );
    if (isEditableTarget || event.ctrlKey || event.metaKey || event.altKey) {
        return;
    }

    const choice = KEY_TO_CHOICE[event.key.toLowerCase()];
    if (!choice) {
        return;
    }

    playRound(choice);
}

moveButtons.forEach((button) => {
    button.addEventListener("click", () => {
        playRound(button.dataset.choice);
    });
});

resetButton.addEventListener("click", resetScore);
document.addEventListener("keydown", handleKeyboardChoice);

updateScoreboard();
