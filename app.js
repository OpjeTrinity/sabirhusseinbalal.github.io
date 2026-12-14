
// Red particles
const snowContainer = document.querySelector('.snow');
const snowflakeCount = 60;
const reduceMotion = window.matchMedia(
    '(prefers-reduced-motion: reduce)'
).matches;

if (snowContainer && !reduceMotion) {
    for (let i = 0; i < snowflakeCount; i++) {
        const snowflake = document.createElement('div');
        snowflake.classList.add('snowflake');

        // Random size: 4px to 10px
        const size = Math.random() * 6 + 4;
        snowflake.style.width = `${size}px`;
        snowflake.style.height = `${size}px`;

        // Random horizontal position
        snowflake.style.left = `${Math.random() * 100}%`;

        // Start at different points in the animation
        const duration = Math.random() * 10 + 8;
        snowflake.style.animationDuration = `${duration}s`;
        snowflake.style.animationDelay = `-${Math.random() * duration}s`;

        snowContainer.appendChild(snowflake);
    }
}


// Game helpers

function formatLabel(value) {
    return value
        .replace(/[-_]/g, ' ')
        .replace(/\b\w/g, letter => letter.toUpperCase());
}


// Create device, control and game-tag groups

function addMetaGroup(container, label, values, type) {
    if (!Array.isArray(values) || values.length === 0) {
        return;
    }

    const group = document.createElement('div');
    group.className = 'game-meta-group';

    const heading = document.createElement('span');
    heading.className = 'game-meta-label';
    heading.textContent = label;

    group.appendChild(heading);

    values.forEach(value => {
        if (typeof value !== 'string' || !value.trim()) {
            return;
        }

        const chip = document.createElement('span');
        chip.className = `game-chip ${type}`;
        chip.textContent = formatLabel(value.trim());

        group.appendChild(chip);
    });

    if (group.children.length > 1) {
        container.appendChild(group);
    }
}


// Create game cards

function createGameCard(game) {
    const card = document.createElement('div');
    card.className = 'game';

    // Only the first contributor gets a badge.
    // Their badge appears only on their first game.
    const isFirstContributorGame =
        game.firstContributor === true ||
        (
            game.contributorNumber === 1 &&
            game.isFirstGame === true
        );

    if (isFirstContributorGame) {
        card.classList.add('first-contributor-game');

        const badge = document.createElement('span');
        badge.className = 'game-badge';
        badge.textContent = '1st contributor';

        card.appendChild(badge);
    }

    // Game information

    const info = document.createElement('div');
    info.className = 'game-info';

    const title = document.createElement('h3');
    title.textContent = game.name || 'Untitled Game';

    const author = document.createElement('p');
    author.className = 'game-author';
    author.append('by ');

    const authorLink = document.createElement('a');

    authorLink.href =
        `https://github.com/${encodeURIComponent(game.author || '')}`;

    authorLink.target = '_blank';
    authorLink.rel = 'noopener noreferrer';
    authorLink.textContent = game.author || 'Unknown';

    author.appendChild(authorLink);
    info.append(title, author);

    // Game description

    if (typeof game.description === 'string' && game.description.trim()) {
        const description = document.createElement('p');
        description.className = 'game-description';
        description.textContent = game.description;

        info.appendChild(description);
    }

    // Game metadata

    const meta = document.createElement('div');
    meta.className = 'game-meta';

    addMetaGroup(meta, 'Devices', game.platforms, 'platform');
    addMetaGroup(meta, 'Controls', game.controls, 'control');
    addMetaGroup(meta, 'Tags', game.tags, 'tag');

    if (meta.children.length > 0) {
        info.appendChild(meta);
    }

    // Game actions

    const actions = document.createElement('div');
    actions.className = 'game-actions';

    const playLink = document.createElement('a');
    playLink.className = 'play-link';
    playLink.href = game.url;
    playLink.target = '_blank';
    playLink.rel = 'noopener noreferrer';
    playLink.textContent = 'Play';

    actions.appendChild(playLink);

    card.append(info, actions);

    return card;
}


const gameSearch = document.getElementById('game-search');
const emptyMessage = document.getElementById('game-search-empty');

function filterGames() {
    const query = gameSearch.value.trim().toLowerCase();
    let matches = 0;

    for (const card of document.querySelectorAll('#game-list .game')) {
        const fields = card.querySelectorAll('h3, .game-author a, .game-chip.tag');
        card.hidden = query !== '' && !Array.from(fields).some(field =>
            field.textContent.toLowerCase().includes(query)
        );
        if (!card.hidden) matches++;
    }

    emptyMessage.hidden = !query || matches > 0;
}

gameSearch.addEventListener('input', filterGames);
gameSearch.hidden = false;
filterGames();

// Load games from data/games.json

async function loadGames() {
    const gameList = document.getElementById('game-list');
    const contributorList = document.getElementById('contributor-list');

    try {
        const response = await fetch('data/games.json');

        if (!response.ok) {
            throw new Error('Could not load games.json');
        }

        const data = await response.json();

        const games = Array.isArray(data.games) ? data.games : [];

        const contributors =
            Array.isArray(data.contributors) ? data.contributors : [];

        // Update community statistics

        document.getElementById('total-games').textContent =
            Number(data.totalGames) || games.length;

        document.getElementById('total-contributors').textContent =
            Number(data.totalContributors) || contributors.length;

        // Display games

        if (gameList && games.length > 0) {
            gameList.textContent = '';

            games.forEach(game => {
                gameList.appendChild(createGameCard(game));
            });
            filterGames();
        }

        // Display contributors

        if (contributorList && contributors.length > 0) {
            contributorList.textContent = '';

            contributors.forEach(person => {
                const card = document.createElement('div');
                card.className = 'contributor';

                // GitHub profile picture

                const avatar = document.createElement('img');

                avatar.src =
                    'https://github.com/' +
                    encodeURIComponent(person.username) +
                    '.png?size=112';

                avatar.alt = person.username + ' profile picture';
                avatar.width = 56;
                avatar.height = 56;
                avatar.loading = 'lazy';

                // Hide image if GitHub doesn't provide it.

                avatar.addEventListener('error', () => {
                    avatar.hidden = true;
                });

                // Contributor information

                const info = document.createElement('div');

                const name = document.createElement('h3');

                const number = Number(person.number);

                name.textContent =
                    Number.isInteger(number) && number > 0
                        ? `#${number} ${person.username}`
                        : person.username;

                // Contributor's game count

                const gameCount = Number(person.games);

                const totalGames =
                    Number.isInteger(gameCount) && gameCount >= 0
                        ? gameCount
                        : 0;

                const gameTotal = document.createElement('p');

                gameTotal.textContent =
                    `${totalGames} ${totalGames === 1 ? 'game' : 'games'}`;

                // Profile link

                const link = document.createElement('a');
                link.href = person.profile;
                link.target = '_blank';
                link.rel = 'noopener noreferrer';
                link.textContent = 'View profile';

                info.append(name, gameTotal, link);

                card.append(avatar, info);

                contributorList.appendChild(card);
            });
        }

    } catch (error) {
        console.error(error);

        // Existing "getting ready" messages remain visible.
    }
}

loadGames();
