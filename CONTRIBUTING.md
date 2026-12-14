# CONTRIBUTING

Hey! Thanks for wanting to contribute here.

This project is created for people who like to create, learn and share. Don't need to be an expert. You can start with a small idea, fix something or help someone else.

Every contribution is welcome. Let's build this together!

## What can you contribute?

There are different ways to help. Pick something you enjoy!

### 1. Add a new game

Have a game idea? Make it and share it with us!

You can build a puzzle, arcade game, quiz, board game or something completely different.

### 2. Fix an existing game

Found a bug? Something not working properly?

Check the open issues, find something you'd like to fix and ask to work on it.

### 3. Improve the website

You can help with the homepage, mobile layout, accessibility, search and other website improvements.

Just make sure the issue specifically asks for the files you want to change.

### 4. Help with documentation

You can improve the README, explain project folders, fix unclear instructions or translate documentation into another language.

### 5. Test and share ideas

Try the games, check them on different devices, report problems or suggest new features.

You don't have to make a game to be part of this project.

## Before you start working on an issue

Please follow this little process so we don't have several people working on the same thing.

1. Open the [issues page](https://github.com/sabirhusseinbalal/sabirhusseinbalal.github.io/issues).
2. Find an issue you'd like to work on.
3. Comment: `I'd like to work on this`.
4. Wait for a maintainer to approve and assign the issue to you.
5. Once assigned, you can start working!

Please work on one assigned issue at a time. This helps us avoid overlapping work and gives other beginners a chance too.

Not sure how to solve something? Ask in the issue. It's completely fine to ask questions before starting.

**For completely new game ideas:** You don't need to find an existing issue first. You can follow the new game instructions below. If you're unsure whether your idea fits, feel free to ask us.

## What we accept

Every game must be:

- **Playable.** Does not require any extra items.
- **Original.** You've made it, and it's not another person's game.
- **Understandable.** If your code is understandable, then it is understandable for another beginner.
- **Finished.** No half-done games.

## The rules 

These are the usual rules for game contributions:

01. Use only `HTML`, `CSS` and `JavaScript`.
02. While use of AI tools is allowed, but you should know what you are submitting.
03. Avoid any frameworks and there are no libraries. Plain code only.
04. No images, audio, video, GIFs, SVG files or custom fonts. Make your visuals with CSS, HTML, text and Unicode characters (like ❤ or ★).
05. One game per folder and one game per Pull Request.
06. Desktop-only and mobile-only games are welcome too. Just mention which devices your game supports.
07. Be able to describe what your code does when I ask. The review is a part of this.
08. Do not copy another contributor's game and do not use characters, names or code that is not original without permission.
09. No ads, no trackers, no malicious code, no network request (no fetch, no external links or scripts).
10. Keep it small. The size of a game folder should not exceed 500KB.

## How to add a new game

### 1. Fork this repository

Click the **Fork** button at the top right of this page.

<img src="assets/fork-button.png" width="400" alt="The Fork button on GitHub">

### 2. Clone your fork

On your fork, click the green **Code** button and copy the link.

<img src="assets/code-button.png" width="400" alt="The green Code button on GitHub">

<img src="assets/copy-link.png" width="400" alt="Copying the repository link">

Then run this in your terminal (replace `your-username` with your GitHub username):

```bash
git clone https://github.com/your-username/sabirhusseinbalal.github.io.git
```

```bash
cd sabirhusseinbalal.github.io
```

### 3. Create a branch

```bash
git switch -c add-your-game-name
```

For example:

```bash
git switch -c add-memory-game
```

<details>
<summary>Got an error with git switch?</summary>

You probably have an older version of Git. Use this instead:

```bash
git checkout -b add-your-game-name
```

</details>

### 4. Create your game folder

Use your GitHub username and your game name:

```text
games/your-username/your-game-name/
```

For example:

```text
games/sabirhusseinbalal/my-game/
```

By default, every game folder must contain exactly these three files:

```text
index.html
style.css
script.js
```

Open `index.html` in your browser and test your game before submitting it.

### 5. Folder structure

Your game should look like this:

```text
games/
└── your-username/
    └── your-game-name/
        ├── index.html
        ├── style.css
        └── script.js
```

A few naming things:

- Use the lowercase version of your GitHub username for the folder.
- Game folder names must use lowercase letters, numbers and hyphens only. No spaces. Example: `number-guess`.
- Always use these three filenames.
- Don't add a README, images or other files inside your game folder.
- Each game gets its own folder and its own pull request.

### 6. Your index.html

Your game page should have:

- Your game name inside `<title>`. It is used as the game name on the homepage.
- A viewport meta tag so the page works correctly on mobile devices.
- A short description.
- Supported device information.
- Game controls.
- A few useful game tags.

You can start with this:

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>My Game Name</title>
    <meta name="description" content="Describe your game here.">

    <!-- Supported devices: desktop, mobile -->
    <meta name="game:platforms" content="desktop, mobile">

    <!-- Controls: keyboard, mouse, touch -->
    <meta name="game:controls" content="keyboard, mouse">

    <!-- Add game tags, separated by commas -->
    <meta name="game:tags" content="puzzle, casual">

    <!-- Optional: GitHub issue number for game likes -->
    <meta name="game:likes-issue" content="">

    <link rel="stylesheet" href="style.css">
</head>
<body>

    <h1>My Game Name</h1>

    <!-- Your game goes here -->

    <script src="script.js"></script>
</body>
</html>
```

Only reference your own game files:

```html
<link rel="stylesheet" href="style.css">
<script src="script.js"></script>
```

### 7. Save and upload your work

```bash
git add games/your-username/your-game-name/
git commit -m "Add memory game"
git push origin add-your-game-name
```

### 8. Open a Pull Request

Go to your fork on GitHub.

Click **Compare & pull request**, fill in the form and send it.

In your PR, explain a few things:

- What your game is.
- How to play it.
- Which devices and controls it supports.
- How your code works.

If you're working on an existing issue, include:

```text
Closes #123
```

Replace `123` with the actual issue number.

## Working on the main website

Some issues ask you to improve the homepage, fix a page or work on documentation.

For those tasks:

- Only edit the files mentioned in the issue.
- Follow the issue's instructions.
- Don't change unrelated sections.
- Test your changes before opening a PR.

For normal game contributions, don't change the main website files:

- `index.html`
- `style.css`
- `app.js`
- Anything inside `data/`

If an approved issue specifically asks you to edit these files, you may change the parts needed for that task.

**A small warning about generated content:**

Some sections of the main `index.html` are updated automatically by Python and GitHub Actions.

Don't manually edit content inside these markers:

```html
<!-- GAMES:START -->
<!-- GAMES:END -->

<!-- CONTRIBUTORS:START -->
<!-- CONTRIBUTORS:END -->

<!-- TOTAL_GAMES:START -->
<!-- TOTAL_GAMES:END -->

<!-- TOTAL_CONTRIBUTORS:START -->
<!-- TOTAL_CONTRIBUTORS:END -->
```

The scripts manage these sections for us.

---

## About the rules

Rules are here to keep things safe and running smoothly, not to stop good ideas.

Broke a rule? Don't panic!

Perhaps, you need an additional image, sounds, even more files, or a bit more space. Simply write the reason in your PR.

If you are doing a project that I like, it's safe and will not cause problems for people who visit the site, I might make an exception. I may also help compress or optimize your assets.

Don't abandon a good idea because it does not meet all the guidelines. :3

**One thing, however, never is okay – harmful code, malware, data stealing and unwanted tracking.**

## Review

I will review your game and let you know if anything is amiss.

Please don't feel bad if I give you suggestions for changes. This is what is meant by contributing and we can learn from it together.

## License

By contributing, you agree to share your game under this project's [MIT License](LICENSE).

## Questions?

Something confusing? Need help?

Start a discussion or leave a comment on your issue. There is no such thing as a silly question here!

Thanks for being part of Small Browser Games. :3
