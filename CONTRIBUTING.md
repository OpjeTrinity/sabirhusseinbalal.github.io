# CONTRIBUTING

Hey! Thanks for wanting to add your game here.

This project is created for people who like to create and share games. Don't need to be an expert. Simply come up with an idea and try it out!

## What we accept

Every game must be:

- **Playable.** Does not require any extra items.
- **Original.** You've made it and it's not another person's game.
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

## How to contribute

### 1. Fork this repository

Click the **Fork** button at the top right of this page.

<img src="assets/fork-button.png" width="400" alt="The Fork button on GitHub">

### 2. Clone your fork

On your fork, click the green **Code** button and copy the link.

<img src="assets/code-button.png" width="400" alt="The green Code button on GitHub">

<img src="assets/copy-link.png" width="400" alt="Copying the repository link">

Then run this in your terminal (use your own username):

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

For example: `git switch -c add-memory-game`

<details>
<summary>Got an error with git switch?</summary>

You probably have an older version of Git. Use this instead:

```bash
git checkout -b add-your-game-name
```

</details>

### 4. Add your game

Create a folder, using your GitHub username and your game name:

```
games/your-username/your-game-name/
```

By default, put these three files inside:

```
index.html
style.css
script.js
```

Open `index.html` in your browser and test your game.

## 5. Folder structure

```
games/
└── your-username/
    └── your-game-name/
        ├── index.html
        ├── style.css
        └── script.js
```

A few naming things:

- Use the lowercase version of your GitHub username.
- Game folder names are all lowercase with only numbers, letters and hyphens. No spaces. Example: `number-guess`.
- There are exactly these three files, and they are always named as such in every game.
- No README, image or other file in a game folder.
- Games can be added as you like. Each is assigned its own folder and its own pull request.

- For normal game contributions, don't change the main website files (`index.html`, `style.css`, `app.js` or anything in `data/`).

- If you're working on a separate issue that specifically asks you to update the website, you may edit the files mentioned in that issue after maintainer approval and assignment.

- Some sections of the main `index.html` are generated automatically by Python. Don't manually edit content inside the `GAMES`, `CONTRIBUTORS`, `TOTAL_GAMES` or `TOTAL_CONTRIBUTORS` markers. Those sections are updated by GitHub Actions.

## Your index.html

our game page should have:

- Your game name inside `<title>`. It is used as the name for the game on the website.
- This line in the `<head>`, so it works on phones:

You can start from this:

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>My Game Name</title>
    <meta name="description" content="">

    <!-- Supported devices: desktop, mobile, or desktop, mobile -->
    <meta name="game:platforms" content="">

    <!-- Controls: keyboard, mouse, touch -->
    <meta name="game:controls" content="">

    <!-- Add game tags, separated by commas -->
    <meta name="game:tags" content="">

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

- Only works with your files:

```html
<link rel="stylesheet" href="style.css">
<script src="script.js"></script>
```

### 6. Save and upload your work

```bash
git add .
git commit -m "Add memory game"
git push origin add-your-game-name
```

## 7. Open a Pull Request

Go to your fork on GitHub. Click **Compare & pull request**, fill in the form, and send it. I'll review it and reply.

In a pull request discuss a few lines about:

- What your game is
- How to play it
- How your code is structured (e.g., the use of variables)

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

Start a discussion and inquire. There is no such thing as a small question!
