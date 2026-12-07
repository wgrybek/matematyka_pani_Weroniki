import streamlit as st
import streamlit.components.v1 as components

_WAGA_HTML = r"""<!DOCTYPE html>
<html lang="pl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Waga metryczna</title>
    <link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap" rel="stylesheet">
    <style>
        * {
            box-sizing: border-box;
        }

        body {
            margin: 0;
            padding: 12px;
            background: transparent;
            font-family: 'EB Garamond', Georgia, serif;
            color: #111827;
            user-select: none;
        }

        button,
        input,
        select,
        textarea {
            font-family: 'EB Garamond', Georgia, serif;
        }

        .sheet-box {
            position: relative;
            max-width: 1120px;
            margin: 0 auto;
            background: #ffffff;
            border: 1.5px solid #9ca3af;
            border-radius: 6px;
            padding: 24px 28px;
            overflow: hidden;
        }

        .confetti-layer {
            position: fixed;
            inset: 0;
            pointer-events: none;
            overflow: hidden;
            z-index: 999;
        }

        .confetti-piece {
            position: absolute;
            top: -18px;
            width: 9px;
            height: 14px;
            border-radius: 2px;
            opacity: 0.95;
            animation: confetti-fall var(--fall-duration, 2.2s) cubic-bezier(0.22, 0.65, 0.36, 1) var(--fall-delay, 0s) forwards;
        }

        @keyframes confetti-fall {
            0% {
                transform: translate3d(0, 0, 0) rotate(0deg);
                opacity: 1;
            }
            85% {
                opacity: 1;
            }
            100% {
                transform: translate3d(var(--drift-x, 0px), 105vh, 0) rotate(var(--spin-deg, 540deg));
                opacity: 0;
            }
        }

        .top-bar {
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            align-items: center;
            gap: 12px;
            padding-bottom: 12px;
            margin-bottom: 18px;
            border-bottom: 2px solid #111827;
        }

        .sheet-title {
            font-size: 30px;
            font-weight: 700;
            line-height: 1.15;
            margin: 0;
        }

        .mode-group {
            display: inline-flex;
            border: 1px solid #111827;
            border-radius: 6px;
            overflow: hidden;
            background: #ffffff;
        }

        .mode-btn {
            border: none;
            background: transparent;
            padding: 6px 15px;
            font-size: 16px;
            font-weight: 600;
            color: #111827;
            cursor: pointer;
        }

        .mode-btn.active {
            background: #111827;
            color: #ffffff;
        }

        .quiz-box {
            display: none;
            background: #f9fafb;
            border: 1px solid #111827;
            border-left: 4px solid #111827;
            border-radius: 6px;
            padding: 12px 16px;
            margin-bottom: 18px;
            justify-content: space-between;
            align-items: center;
            gap: 12px;
            flex-wrap: wrap;
        }

        .quiz-box.visible {
            display: flex;
        }

        .quiz-label {
            font-size: 13px;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.04em;
            color: #4b5563;
        }

        .quiz-title {
            font-size: 22px;
            font-weight: 700;
            margin: 2px 0;
        }

        .quiz-desc {
            font-size: 17px;
            color: #111827;
            margin: 0;
        }

        .layout-grid {
            display: grid;
            grid-template-columns: 1.35fr 1fr;
            gap: 22px;
            align-items: start;
        }

        .panel {
            border: 1px solid #d1d5db;
            border-radius: 6px;
            padding: 16px;
            background: #ffffff;
        }

        .scale-stage {
            position: relative;
            min-height: 365px;
            background: #ffffff;
            border: 1px solid #d1d5db;
            border-radius: 6px;
            padding: 16px 12px 18px;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: flex-end;
            overflow: hidden;
        }

        .toast {
            position: absolute;
            top: 10px;
            background: #111827;
            color: #ffffff;
            font-size: 15px;
            font-weight: 600;
            padding: 6px 12px;
            border-radius: 6px;
            opacity: 0;
            pointer-events: none;
            transition: opacity 0.25s ease;
            z-index: 30;
        }

        .toast.show {
            opacity: 1;
        }

        /* Stojak oraz nieruchoma podziałka co 100 g do 1 kg (±90°) */
        .stand-svg {
            position: absolute;
            bottom: 12px;
            left: 50%;
            transform: translateX(-50%);
            width: 520px;
            max-width: 100%;
            height: 255px;
            pointer-events: none;
            z-index: 2;
        }

        /* Prosta czerwona wskazówka zaczynająca się na środku półkola (260, 114) */
        .pointer-group {
            transform-origin: 260px 114px;
            transition: transform 0.55s cubic-bezier(0.34, 1.2, 0.64, 1);
        }

        /* Obrotowa belka z szalkami (maks. przechył ±4°) */
        .beam-assembly {
            position: relative;
            width: 100%;
            max-width: 520px;
            height: 220px;
            z-index: 10;
            margin-bottom: 52px;
            transform-origin: 50% 164px;
            transition: transform 0.55s cubic-bezier(0.34, 1.2, 0.64, 1);
        }

        .beam-svg {
            position: absolute;
            inset: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
        }

        .pan-zone {
            position: absolute;
            top: -12px;
            width: 208px;
            height: 134px;
            display: flex;
            flex-direction: column;
            justify-content: flex-end;
            align-items: center;
            border-radius: 6px;
            transition: background-color 0.2s ease, outline 0.2s ease;
        }

        .pan-zone.left {
            left: -12px;
        }

        .pan-zone.right {
            right: -12px;
        }

        .pan-zone.drag-over {
            background: rgba(17, 24, 39, 0.06);
            outline: 2px dashed #111827;
        }

        /* Stos po 2 obiekty na piętro (maks. 5 pięter = 10 obiektów), lekko uniesiony nad szalką */
        .pan-items {
            width: 100%;
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 3px 4px;
            padding: 0 2px 14px;
            align-content: end;
        }

        .placed-chip {
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 3px;
            min-width: 0;
            padding: 2px 5px;
            border-radius: 4px;
            border: 1px solid #111827;
            background: #ffffff;
            font-size: 12px;
            font-weight: 700;
            color: #111827;
            cursor: pointer;
            line-height: 1.15;
            overflow: hidden;
        }

        .placed-chip-label {
            overflow: hidden;
            text-overflow: ellipsis;
            white-space: nowrap;
        }

        .placed-chip:hover {
            background: #111827;
            color: #ffffff;
        }

        /* Okienko różnicy wag */
        .diff-box {
            margin-top: 12px;
            background: #f9fafb;
            border: 1px solid #d1d5db;
            border-radius: 6px;
            padding: 10px 14px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 12px;
            flex-wrap: wrap;
        }

        .diff-label {
            font-size: 13px;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.04em;
            color: #4b5563;
        }

        .diff-main {
            font-size: 24px;
            font-weight: 700;
            color: #111827;
            line-height: 1.15;
        }

        .diff-sub {
            font-size: 16px;
            font-weight: 600;
            color: #374151;
        }

        .actions-row {
            display: flex;
            justify-content: space-between;
            gap: 8px;
            flex-wrap: wrap;
            margin-top: 12px;
            padding-top: 12px;
            border-top: 1px solid #e5e7eb;
        }

        .btn {
            border: 1px solid #111827;
            background: #ffffff;
            color: #111827;
            border-radius: 6px;
            padding: 6px 14px;
            font-size: 15px;
            font-weight: 600;
            cursor: pointer;
        }

        .btn:hover {
            background: #111827;
            color: #ffffff;
        }

        .library-title {
            font-size: 22px;
            font-weight: 700;
            margin: 0 0 10px;
        }

        .tabs-bar {
            display: flex;
            gap: 6px;
            border-bottom: 1px solid #d1d5db;
            padding-bottom: 8px;
            margin-bottom: 12px;
            flex-wrap: wrap;
        }

        .tab-btn {
            border: 1px solid #9ca3af;
            background: #ffffff;
            color: #111827;
            border-radius: 5px;
            padding: 5px 12px;
            font-size: 15px;
            font-weight: 600;
            cursor: pointer;
        }

        .tab-btn.active {
            background: #111827;
            color: #ffffff;
            border-color: #111827;
        }

        .items-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 8px;
            max-height: 360px;
            overflow-y: auto;
        }

        .item-card {
            border: 1px solid #d1d5db;
            border-radius: 6px;
            padding: 8px;
            background: #ffffff;
            text-align: center;
            cursor: grab;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }

        .item-card:hover {
            border-color: #111827;
        }

        .item-icon {
            font-size: 20px;
            line-height: 1.2;
        }

        .item-name {
            font-size: 16px;
            font-weight: 700;
            margin-top: 3px;
        }

        .item-sub {
            font-size: 13px;
            color: #4b5563;
            margin-top: 1px;
        }

        .item-btns {
            display: flex;
            gap: 4px;
            margin-top: 7px;
            padding-top: 6px;
            border-top: 1px solid #e5e7eb;
        }

        .add-btn {
            flex: 1;
            border: 1px solid #111827;
            background: #ffffff;
            color: #111827;
            border-radius: 4px;
            padding: 3px 4px;
            font-size: 14px;
            font-weight: 600;
            cursor: pointer;
        }

        .add-btn:hover {
            background: #111827;
            color: #ffffff;
        }

        .hint-box {
            margin-top: 14px;
            padding-top: 12px;
            border-top: 1px solid #e5e7eb;
            font-size: 15px;
            color: #111827;
        }

        .hint-title {
            font-weight: 700;
            margin-bottom: 6px;
        }

        .hint-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 6px;
        }

        .hint-cell {
            background: #f9fafb;
            border: 1px solid #d1d5db;
            border-radius: 5px;
            padding: 5px 8px;
        }

        @media (max-width: 860px) {
            .layout-grid {
                grid-template-columns: 1fr;
            }
            .items-grid {
                grid-template-columns: repeat(2, 1fr);
            }
            .pan-zone {
                width: 152px;
            }
        }
    </style>
</head>
<body>
    <div id="confetti-layer" class="confetti-layer"></div>

    <div class="sheet-box">
        <div class="top-bar">
            <h1 class="sheet-title">Waga metryczna</h1>
            <div class="mode-group">
                <button id="btn-mode-free" class="mode-btn active" onclick="setAppMode('free')">Swobodny</button>
                <button id="btn-mode-quiz" class="mode-btn" onclick="setAppMode('quiz')">Zadania</button>
            </div>
        </div>

        <div id="quiz-box" class="quiz-box">
            <div>
                <div class="quiz-label">Zadanie</div>
                <div id="quiz-title" class="quiz-title">Truskawka</div>
                <p id="quiz-desc" class="quiz-desc">Zrównoważ masę na wadze.</p>
            </div>
            <button class="btn" onclick="nextChallenge()">Następne zadanie →</button>
        </div>

        <div class="layout-grid">
            <div class="panel">
                <div class="scale-stage">
                    <div id="toast-notification" class="toast">Limit 10 obiektów na szalce.</div>

                    <!-- Podstawa stojaka z prostym słupkiem, nieruchoma podziałka (co 100 g do 1 kg, ±90°) oraz czerwona wskazówka -->
                    <svg class="stand-svg" viewBox="0 0 520 255">
                        <!-- Nieruchoma skala wachlarzowa co 100 g (od -1000 g do +1000 g, ±90°, co 9 deg) -->
                        <g id="dial-ticks" stroke="#111827" stroke-width="1.3"></g>
                        <path d="M 222 114 A 38 38 0 0 1 298 114" fill="none" stroke="#111827" stroke-width="2" />

                        <!-- Podstawa i prosty słupek stojaka -->
                        <g fill="#111827">
                            <rect x="204" y="236" width="112" height="8" rx="3" />
                            <rect x="216" y="228" width="88" height="7" rx="2" />
                            <path d="M 232 228 Q 244 214 244 164 L 276 164 Q 276 214 288 228 Z" />
                        </g>

                        <!-- Prosta czerwona wskazówka od środka półkola (260, 114) do krawędzi łuku (260, 76) -->
                        <g id="scale-pointer" class="pointer-group">
                            <line x1="260" y1="114" x2="260" y2="76" stroke="#b91c1c" stroke-width="2.5" stroke-linecap="round" />
                            <circle cx="260" cy="114" r="3.5" fill="#b91c1c" />
                        </g>
                    </svg>

                    <!-- Ruchoma belka z dwiema szalkami -->
                    <div id="beam-assembly" class="beam-assembly">
                        <svg class="beam-svg" viewBox="0 0 520 220">
                            <!-- Główna pozioma belka -->
                            <rect x="86" y="159" width="348" height="10" rx="5" fill="#111827" />

                            <!-- Lewy wspornik i szalka -->
                            <rect x="86" y="140" width="10" height="22" fill="#111827" />
                            <polygon points="66,140 116,140 110,147 72,147" fill="#111827" />
                            <path d="M 10 126 L 172 126 L 166 135 L 18 135 Z" fill="#111827" />
                            <circle cx="91" cy="164" r="13" fill="#111827" />
                            <circle cx="91" cy="164" r="5" fill="#ffffff" />

                            <!-- Prawy wspornik i szalka -->
                            <rect x="424" y="140" width="10" height="22" fill="#111827" />
                            <polygon points="404,140 454,140 448,147 410,147" fill="#111827" />
                            <path d="M 348 126 L 510 126 L 502 135 L 354 135 Z" fill="#111827" />
                            <circle cx="429" cy="164" r="13" fill="#111827" />
                            <circle cx="429" cy="164" r="5" fill="#ffffff" />
                        </svg>

                        <div id="left-drop-zone"
                             class="pan-zone left"
                             ondragover="handleDragOver(event)"
                             ondragleave="handleDragLeave(event)"
                             ondrop="handleDrop(event, 'left')">
                            <div id="left-pan-items" class="pan-items"></div>
                        </div>

                        <div id="right-drop-zone"
                             class="pan-zone right"
                             ondragover="handleDragOver(event)"
                             ondragleave="handleDragLeave(event)"
                             ondrop="handleDrop(event, 'right')">
                            <div id="right-pan-items" class="pan-items"></div>
                        </div>
                    </div>
                </div>

                <!-- Okienko z różnicą wag -->
                <div class="diff-box">
                    <div>
                        <div class="diff-label">Różnica wag</div>
                        <div id="diff-value" class="diff-main">0 g</div>
                    </div>
                    <div id="diff-status" class="diff-sub">Szalki w równowadze</div>
                </div>

                <div class="actions-row">
                    <button class="btn" onclick="clearPan('left')">Wyczyść lewą</button>
                    <button class="btn" onclick="resetScale()">Wyczyść obie</button>
                    <button class="btn" onclick="clearPan('right')">Wyczyść prawą</button>
                </div>
            </div>

            <div class="panel">
                <h2 class="library-title">Odważniki i przedmioty</h2>
                <div class="tabs-bar">
                    <button id="tab-weights_small" class="tab-btn active" onclick="switchTab('weights_small')">1 g – 50 g</button>
                    <button id="tab-weights_large" class="tab-btn" onclick="switchTab('weights_large')">100 g – 1 kg</button>
                    <button id="tab-objects" class="tab-btn" onclick="switchTab('objects')">Przedmioty</button>
                </div>

                <div id="palette-items-container" class="items-grid"></div>

                <div class="hint-box">
                    <div class="hint-title">Przelicznik jednostek</div>
                    <div class="hint-grid">
                        <div class="hint-cell"><strong>1 dag</strong> = 10 g</div>
                        <div class="hint-cell"><strong>1 kg</strong> = 100 dag = 1000 g</div>
                        <div class="hint-cell"><strong>1 g</strong> = 1000 mg</div>
                        <div class="hint-cell"><strong>½ kg</strong> = 50 dag = 500 g</div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <script>
        const ITEM_LIBRARY = [
            { id: 'm1', name: '1 g', category: 'weights_small', massGrams: 1, icon: '💰' },
            { id: 'm2', name: '2 g', category: 'weights_small', massGrams: 2, icon: '💰' },
            { id: 'm5', name: '5 g', category: 'weights_small', massGrams: 5, icon: '💰' },
            { id: 'm10', name: '10 g', category: 'weights_small', massGrams: 10, icon: '💰', sub: '1 dag' },
            { id: 'm20', name: '20 g', category: 'weights_small', massGrams: 20, icon: '💰', sub: '2 dag' },
            { id: 'm50', name: '50 g', category: 'weights_small', massGrams: 50, icon: '💰', sub: '5 dag' },

            { id: 'm100', name: '100 g', category: 'weights_large', massGrams: 100, icon: '💰', sub: '10 dag' },
            { id: 'm200', name: '200 g', category: 'weights_large', massGrams: 200, icon: '💰', sub: '20 dag' },
            { id: 'm500', name: '500 g', category: 'weights_large', massGrams: 500, icon: '💰', sub: '50 dag' },
            { id: 'm1000', name: '1 kg', category: 'weights_large', massGrams: 1000, icon: '💰', sub: '100 dag' },

            { id: 'o1', name: 'Piórko', category: 'objects', massGrams: 1, icon: '🪶', sub: '1 g' },
            { id: 'o2', name: 'Moneta 5 zł', category: 'objects', massGrams: 7, icon: '🪙', sub: '7 g' },
            { id: 'o_straw', name: 'Truskawka', category: 'objects', massGrams: 20, icon: '🍓', sub: '2 dag (20 g)' },
            { id: 'o3', name: 'Jabłko', category: 'objects', massGrams: 150, icon: '🍎', sub: '15 dag (150 g)' },
            { id: 'o4', name: 'Smartfon', category: 'objects', massGrams: 180, icon: '📱', sub: '18 dag (180 g)' },
            { id: 'o5', name: 'Woda 500 ml', category: 'objects', massGrams: 500, icon: '🧴', sub: '50 dag (500 g)' },
            { id: 'o6', name: 'Książka', category: 'objects', massGrams: 800, icon: '📖', sub: '80 dag (800 g)' },
            { id: 'o7', name: 'Laptop', category: 'objects', massGrams: 1500, icon: '💻', sub: '1 kg 50 dag' },
            { id: 'o8', name: 'Kot', category: 'objects', massGrams: 4000, icon: '🐱', sub: '4 kg (400 dag)' },
        ];

        const QUIZ_TEMPLATES = [
            {
                baseId: 'o_straw',
                label: 'Truskawka',
                minGrams: 10,
                maxGrams: 35,
                stepGrams: 1
            },
            {
                baseId: 'o2',
                label: 'Moneta 5 zł',
                minGrams: 3,
                maxGrams: 12,
                stepGrams: 1
            },
            {
                baseId: 'o3',
                label: 'Jabłko',
                minGrams: 110,
                maxGrams: 220,
                stepGrams: 5
            },
            {
                baseId: 'o4',
                label: 'Smartfon',
                minGrams: 140,
                maxGrams: 210,
                stepGrams: 5
            },
            {
                baseId: 'o5',
                label: 'Woda 500 ml',
                minGrams: 250,
                maxGrams: 600,
                stepGrams: 10
            },
            {
                baseId: 'o6',
                label: 'Książka',
                minGrams: 450,
                maxGrams: 950,
                stepGrams: 10
            }
        ];

        const CONFETTI_COLORS = ['#dc2626', '#2563eb', '#16a34a', '#eab308', '#9333ea', '#ea580c'];

        const MAX_PAN_ITEMS = 10;
        const MAX_SCALE_GRAMS = 1000; // 1 kg na pełne wychylenie podziałki i wagi
        const STEP_GRAMS = 100;       // kreska co 100 g
        const MAX_DIAL_ANGLE = 90;    // ±90° dla podziałki i wskazówki
        const MAX_BEAM_ANGLE = 4;     // ±4° maksymalnego przechyłu wagi

        let activeTab = 'weights_small';
        let appMode = 'free';
        let currentQuizIndex = 0;
        let leftPan = [];
        let rightPan = [];
        let quizSolvedCelebrated = false;

        function launchConfetti() {
            const layer = document.getElementById('confetti-layer');
            layer.innerHTML = '';
            const count = 65;

            for (let i = 0; i < count; i++) {
                const piece = document.createElement('div');
                piece.className = 'confetti-piece';
                const color = CONFETTI_COLORS[i % CONFETTI_COLORS.length];
                const leftPct = Math.random() * 100;
                const driftX = (Math.random() - 0.5) * 220;
                const spinDeg = (Math.random() > 0.5 ? 1 : -1) * (360 + Math.random() * 540);
                const duration = 1.7 + Math.random() * 1.1;
                const delay = Math.random() * 0.25;
                const width = 7 + Math.random() * 6;
                const height = 10 + Math.random() * 8;

                piece.style.left = `${leftPct}%`;
                piece.style.width = `${width}px`;
                piece.style.height = `${height}px`;
                piece.style.backgroundColor = color;
                piece.style.setProperty('--drift-x', `${driftX.toFixed(1)}px`);
                piece.style.setProperty('--spin-deg', `${spinDeg.toFixed(0)}deg`);
                piece.style.setProperty('--fall-duration', `${duration.toFixed(2)}s`);
                piece.style.setProperty('--fall-delay', `${delay.toFixed(2)}s`);

                layer.appendChild(piece);
            }

            setTimeout(() => {
                layer.innerHTML = '';
            }, 3200);
        }

        function formatDagGrams(grams) {
            const dag = Math.floor(grams / 10);
            const remG = grams % 10;
            if (dag === 0) return `${grams} g`;
            if (remG === 0) return `${dag} dag (${grams} g)`;
            return `${dag} dag ${remG} g (${grams} g)`;
        }

        function randomMassInRange(minG, maxG, stepG) {
            const count = Math.floor((maxG - minG) / stepG) + 1;
            const idx = Math.floor(Math.random() * count);
            return minG + idx * stepG;
        }

        function drawDialTicks() {
            const g = document.getElementById('dial-ticks');
            const cx = 260;
            const cy = 114;
            const rIn = 32;
            const rOut = 38;
            const steps = MAX_SCALE_GRAMS / STEP_GRAMS;

            for (let s = -steps; s <= steps; s++) {
                const grams = Math.abs(s) * STEP_GRAMS;
                const deg = (s / steps) * MAX_DIAL_ANGLE;
                const rad = (deg - 90) * Math.PI / 180;
                const inner = (grams === 500 || grams === 1000) ? rIn - 2.5 : rIn;
                const x1 = cx + inner * Math.cos(rad);
                const y1 = cy + inner * Math.sin(rad);
                const x2 = cx + rOut * Math.cos(rad);
                const y2 = cy + rOut * Math.sin(rad);
                const line = document.createElementNS("http://www.w3.org/2000/svg", "line");
                line.setAttribute("x1", x1.toFixed(1));
                line.setAttribute("y1", y1.toFixed(1));
                line.setAttribute("x2", x2.toFixed(1));
                line.setAttribute("y2", y2.toFixed(1));
                if (s === 0 || grams === 1000) line.setAttribute("stroke-width", "2");
                g.appendChild(line);
            }
        }

        function getTotalMassGrams(panItems) {
            return panItems.reduce((sum, entry) => sum + entry.item.massGrams, 0);
        }

        function formatMassWithKg(grams) {
            if (grams >= 1000) {
                const kg = Math.floor(grams / 1000);
                const rem = grams % 1000;
                return rem > 0 ? `${grams} g (${kg} kg ${rem} g)` : `${grams} g (${kg} kg)`;
            }
            return `${grams} g`;
        }

        function renderPanItems(side, items) {
            const container = document.getElementById(`${side}-pan-items`);
            container.innerHTML = '';
            items.slice(0, MAX_PAN_ITEMS).forEach((entry) => {
                const el = document.createElement('div');
                el.className = 'placed-chip';
                el.title = `${entry.item.name} (${entry.item.massGrams} g) — kliknij, aby usunąć`;
                el.innerHTML = `<span>${entry.item.icon}</span><span class="placed-chip-label">${entry.item.name}</span>`;
                el.onclick = () => removeItemFromPan(side, entry.instanceId);
                container.appendChild(el);
            });
        }

        function updateScaleUI() {
            const leftGrams = getTotalMassGrams(leftPan);
            const rightGrams = getTotalMassGrams(rightPan);
            const diffGrams = rightGrams - leftGrams;
            const absDiff = Math.abs(diffGrams);

            renderPanItems('left', leftPan);
            renderPanItems('right', rightPan);

            const ratio = Math.max(-1, Math.min(1, diffGrams / MAX_SCALE_GRAMS));
            const beamAngle = ratio * MAX_BEAM_ANGLE;
            const pointerAngle = ratio * MAX_DIAL_ANGLE;

            document.getElementById('beam-assembly').style.transform = `rotate(${beamAngle}deg)`;
            document.getElementById('scale-pointer').style.transform = `rotate(${pointerAngle}deg)`;

            const diffValueEl = document.getElementById('diff-value');
            const diffStatusEl = document.getElementById('diff-status');
            diffValueEl.innerText = formatMassWithKg(absDiff);

            if (absDiff === 0) {
                diffStatusEl.innerText = 'Szalki w równowadze';
                if (appMode === 'quiz' && leftPan.length > 0 && !quizSolvedCelebrated) {
                    quizSolvedCelebrated = true;
                    launchConfetti();
                }
            } else {
                quizSolvedCelebrated = false;
                if (diffGrams < 0) {
                    diffStatusEl.innerText = `Lewa szalka cięższa (L: ${leftGrams} g · P: ${rightGrams} g)`;
                } else {
                    diffStatusEl.innerText = `Prawa szalka cięższa (L: ${leftGrams} g · P: ${rightGrams} g)`;
                }
            }
        }

        function showToast(msg) {
            const toast = document.getElementById('toast-notification');
            toast.innerText = msg;
            toast.classList.add('show');
            setTimeout(() => toast.classList.remove('show'), 2000);
        }

        function addItemToPan(side, itemId) {
            const target = side === 'left' ? leftPan : rightPan;
            if (target.length >= MAX_PAN_ITEMS) {
                showToast(`Limit to ${MAX_PAN_ITEMS} obiektów na szalce.`);
                return;
            }
            const item = ITEM_LIBRARY.find(i => i.id === itemId);
            if (!item) return;
            target.push({ instanceId: Date.now() + Math.random(), item });
            updateScaleUI();
        }

        function removeItemFromPan(side, instanceId) {
            if (side === 'left') leftPan = leftPan.filter(i => i.instanceId !== instanceId);
            else rightPan = rightPan.filter(i => i.instanceId !== instanceId);
            updateScaleUI();
        }

        function clearPan(side) {
            if (side === 'left') leftPan = [];
            else rightPan = [];
            updateScaleUI();
        }

        function resetScale() {
            leftPan = [];
            rightPan = [];
            quizSolvedCelebrated = false;
            updateScaleUI();
        }

        function switchTab(cat) {
            activeTab = cat;
            ['weights_small', 'weights_large', 'objects'].forEach(t => {
                document.getElementById(`tab-${t}`).classList.toggle('active', t === cat);
            });
            renderPalette();
        }

        function renderPalette() {
            const container = document.getElementById('palette-items-container');
            container.innerHTML = '';
            ITEM_LIBRARY.filter(i => i.category === activeTab).forEach(item => {
                const card = document.createElement('div');
                card.className = 'item-card';
                card.draggable = true;
                card.ondragstart = (e) => e.dataTransfer.setData('text/plain', item.id);
                card.innerHTML = `
                    <div>
                        <div class="item-icon">${item.icon}</div>
                        <div class="item-name">${item.name}</div>
                        ${item.sub ? `<div class="item-sub">${item.sub}</div>` : ''}
                    </div>
                    <div class="item-btns">
                        <button class="add-btn" onclick="addItemToPan('left', '${item.id}')">+ Lewa</button>
                        <button class="add-btn" onclick="addItemToPan('right', '${item.id}')">+ Prawa</button>
                    </div>
                `;
                container.appendChild(card);
            });
        }

        function handleDragOver(e) {
            e.preventDefault();
            e.currentTarget.classList.add('drag-over');
        }

        function handleDragLeave(e) {
            e.currentTarget.classList.remove('drag-over');
        }

        function handleDrop(e, side) {
            e.preventDefault();
            e.currentTarget.classList.remove('drag-over');
            const id = e.dataTransfer.getData('text/plain');
            if (id) addItemToPan(side, id);
        }

        function setAppMode(mode) {
            appMode = mode;
            document.getElementById('btn-mode-free').classList.toggle('active', mode === 'free');
            document.getElementById('btn-mode-quiz').classList.toggle('active', mode === 'quiz');
            const quizBox = document.getElementById('quiz-box');
            if (mode === 'quiz') {
                quizBox.classList.add('visible');
                loadQuizChallenge(currentQuizIndex);
            } else {
                quizBox.classList.remove('visible');
                resetScale();
            }
        }

        function loadQuizChallenge(idx) {
            quizSolvedCelebrated = false;
            const tpl = QUIZ_TEMPLATES[idx % QUIZ_TEMPLATES.length];
            const baseItem = ITEM_LIBRARY.find(i => i.id === tpl.baseId);
            const randomGrams = randomMassInRange(tpl.minGrams, tpl.maxGrams, tpl.stepGrams);
            const massText = formatDagGrams(randomGrams);

            document.getElementById('quiz-title').innerText = `${tpl.label}: ${massText}`;
            document.getElementById('quiz-desc').innerText = `Dobierz odważniki na lewej szalce, aby zrównoważyć masę ${massText}.`;

            leftPan = [];
            rightPan = [{
                instanceId: Date.now() + Math.random(),
                item: {
                    ...baseItem,
                    massGrams: randomGrams
                }
            }];
            updateScaleUI();
        }

        function nextChallenge() {
            currentQuizIndex = (currentQuizIndex + 1) % QUIZ_TEMPLATES.length;
            loadQuizChallenge(currentQuizIndex);
        }

        drawDialTicks();
        renderPalette();
        updateScaleUI();
    </script>
</body>
</html>
"""


def pokaz_symulator() -> None:
    st.markdown(
        """
        <style>
            .block-container {
                max-width: 1160px !important;
                padding-top: 1.2rem !important;
                padding-bottom: 1.8rem !important;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )
    components.html(_WAGA_HTML, height=700, scrolling=True)
