import streamlit as st
import streamlit.components.v1 as components

_WAGA_HTML = r"""<!DOCTYPE html>
<html lang="pl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Waga metryczna</title>
    <link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,500;0,600;0,700;1,400&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
        * {
            box-sizing: border-box;
        }

        body {
            margin: 0;
            padding: 12px;
            background: transparent;
            font-family: 'Plus Jakarta Sans', sans-serif;
            color: #111827;
            user-select: none;
        }

        .sheet-box {
            max-width: 1120px;
            margin: 0 auto;
            background: #ffffff;
            border: 1.5px solid #9ca3af;
            border-radius: 6px;
            padding: 24px 28px;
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
            font-family: 'EB Garamond', Georgia, serif;
            font-size: 28px;
            font-weight: 700;
            line-height: 1.15;
            margin: 0;
        }

        .mode-group {
            display: inline-flex;
            border: 1px solid #9ca3af;
            border-radius: 6px;
            overflow: hidden;
            background: #f9fafb;
        }

        .mode-btn {
            border: none;
            background: transparent;
            padding: 7px 14px;
            font-size: 13px;
            font-weight: 600;
            color: #374151;
            cursor: pointer;
        }

        .mode-btn.active {
            background: #111827;
            color: #ffffff;
        }

        .quiz-box {
            display: none;
            background: #f9fafb;
            border: 1px solid #9ca3af;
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
            font-size: 11px;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.04em;
            color: #4b5563;
        }

        .quiz-title {
            font-family: 'EB Garamond', Georgia, serif;
            font-size: 20px;
            font-weight: 700;
            margin: 2px 0;
        }

        .quiz-desc {
            font-size: 14px;
            color: #1f2937;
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
            min-height: 330px;
            background: #f9fafb;
            border: 1px solid #d1d5db;
            border-radius: 6px;
            padding: 20px 14px 16px;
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
            font-size: 12px;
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

        .dial-wrap {
            position: absolute;
            top: 12px;
            pointer-events: none;
        }

        .pillar-wrap {
            position: absolute;
            bottom: 12px;
            display: flex;
            flex-direction: column;
            align-items: center;
            z-index: 1;
        }

        .pillar-stem {
            width: 10px;
            height: 155px;
            background: #4b5563;
            border-radius: 3px 3px 0 0;
        }

        .pillar-base {
            width: 156px;
            height: 16px;
            background: #111827;
            border-radius: 4px;
        }

        .beam-container {
            width: 100%;
            max-width: 500px;
            position: relative;
            z-index: 10;
            margin-top: 78px;
            transform-origin: 50% 6px;
            transition: transform 0.55s cubic-bezier(0.34, 1.2, 0.64, 1);
        }

        .beam-bar {
            width: 100%;
            height: 8px;
            background: #111827;
            border-radius: 999px;
            position: relative;
        }

        .needle {
            position: absolute;
            left: 50%;
            bottom: 4px;
            width: 3px;
            height: 54px;
            margin-left: -1.5px;
            background: #b91c1c;
            transform-origin: 50% 100%;
            transition: transform 0.55s cubic-bezier(0.34, 1.2, 0.64, 1);
        }

        .needle::after {
            content: "";
            position: absolute;
            top: -8px;
            left: -4.5px;
            border-left: 6px solid transparent;
            border-right: 6px solid transparent;
            border-bottom: 9px solid #b91c1c;
        }

        .pivot-pin {
            position: absolute;
            left: 50%;
            top: 50%;
            width: 16px;
            height: 16px;
            margin-left: -8px;
            margin-top: -8px;
            background: #ffffff;
            border: 3px solid #111827;
            border-radius: 50%;
            z-index: 20;
        }

        .pans-row {
            width: 100%;
            display: flex;
            justify-content: space-between;
            position: absolute;
            bottom: 10px;
            left: 0;
            right: 0;
            padding: 0 6px;
            pointer-events: none;
        }

        .pan-assembly {
            width: 195px;
            display: flex;
            flex-direction: column;
            align-items: center;
            pointer-events: auto;
            transform-origin: 50% 100%;
            transition: transform 0.55s cubic-bezier(0.34, 1.2, 0.64, 1);
        }

        .drop-zone {
            width: 100%;
            min-height: 132px;
            display: flex;
            flex-direction: column;
            justify-content: flex-end;
            align-items: center;
            border-radius: 6px;
            transition: background-color 0.2s ease, outline 0.2s ease;
        }

        .drop-zone.drag-over {
            background: rgba(17, 24, 39, 0.06);
            outline: 2px dashed #111827;
        }

        .pan-items {
            width: 100%;
            min-height: 44px;
            max-height: 102px;
            overflow-y: auto;
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            align-items: flex-end;
            gap: 5px;
            padding-bottom: 6px;
        }

        .placed-chip {
            display: inline-flex;
            align-items: center;
            gap: 5px;
            padding: 3px 8px;
            border-radius: 5px;
            border: 1px solid #6b7280;
            background: #ffffff;
            font-size: 12px;
            font-weight: 600;
            color: #111827;
            cursor: pointer;
        }

        .placed-chip:hover {
            background: #fee2e2;
            border-color: #b91c1c;
        }

        .shelf {
            width: 100%;
            height: 24px;
            background: #e5e7eb;
            border: 1.5px solid #111827;
            border-radius: 4px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 11px;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.03em;
        }

        .shelf-post {
            width: 8px;
            height: 12px;
            background: #374151;
        }

        .actions-row {
            display: flex;
            justify-content: space-between;
            gap: 8px;
            flex-wrap: wrap;
            margin-top: 14px;
            padding-top: 12px;
            border-top: 1px solid #e5e7eb;
        }

        .btn {
            border: 1px solid #9ca3af;
            background: #ffffff;
            color: #111827;
            border-radius: 6px;
            padding: 7px 12px;
            font-size: 12px;
            font-weight: 600;
            cursor: pointer;
        }

        .btn:hover {
            background: #f3f4f6;
        }

        .btn-reset {
            border-color: #111827;
            background: #f9fafb;
        }

        .library-title {
            font-family: 'EB Garamond', Georgia, serif;
            font-size: 20px;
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
            border: 1px solid #d1d5db;
            background: #f9fafb;
            color: #374151;
            border-radius: 5px;
            padding: 5px 10px;
            font-size: 12px;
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
            background: #f9fafb;
            text-align: center;
            cursor: grab;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }

        .item-card:hover {
            border-color: #111827;
            background: #ffffff;
        }

        .item-icon {
            font-size: 20px;
            line-height: 1.2;
        }

        .item-name {
            font-size: 12px;
            font-weight: 700;
            margin-top: 3px;
        }

        .item-sub {
            font-size: 10px;
            color: #6b7280;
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
            border: 1px solid #9ca3af;
            background: #ffffff;
            color: #111827;
            border-radius: 4px;
            padding: 3px 4px;
            font-size: 11px;
            font-weight: 600;
            cursor: pointer;
        }

        .add-btn:hover {
            background: #111827;
            color: #ffffff;
            border-color: #111827;
        }

        .hint-box {
            margin-top: 14px;
            padding-top: 12px;
            border-top: 1px solid #e5e7eb;
            font-size: 12px;
            color: #374151;
        }

        .hint-title {
            font-weight: 700;
            margin-bottom: 6px;
            color: #111827;
        }

        .hint-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 6px;
        }

        .hint-cell {
            background: #f9fafb;
            border: 1px solid #e5e7eb;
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
            .pan-assembly {
                width: 140px;
            }
        }
    </style>
</head>
<body>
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
                <div id="quiz-title" class="quiz-title">Truskawka (20 g)</div>
                <p id="quiz-desc" class="quiz-desc">Zrównoważ masę na wadze.</p>
            </div>
            <button class="btn" onclick="nextChallenge()">Następne zadanie →</button>
        </div>

        <div class="layout-grid">
            <div class="panel">
                <div class="scale-stage">
                    <div id="toast-notification" class="toast">Limit 10 obiektów na szalce.</div>

                    <div class="dial-wrap">
                        <svg width="128" height="54" viewBox="0 0 120 55">
                            <path d="M 15 50 A 45 45 0 0 1 105 50" fill="none" stroke="#9ca3af" stroke-width="4" stroke-linecap="round"/>
                            <line x1="60" y1="6" x2="60" y2="18" stroke="#16a34a" stroke-width="3" stroke-linecap="round"/>
                            <line x1="38" y1="14" x2="42" y2="22" stroke="#9ca3af" stroke-width="1.5"/>
                            <line x1="82" y1="14" x2="78" y2="22" stroke="#9ca3af" stroke-width="1.5"/>
                        </svg>
                    </div>

                    <div class="pillar-wrap">
                        <div class="pillar-stem"></div>
                        <div class="pillar-base"></div>
                    </div>

                    <div id="scale-beam" class="beam-container">
                        <div class="beam-bar">
                            <div id="scale-needle" class="needle"></div>
                            <div class="pivot-pin"></div>
                        </div>

                        <div class="pans-row">
                            <div id="left-pan-assembly" class="pan-assembly">
                                <div id="left-drop-zone"
                                     class="drop-zone"
                                     ondragover="handleDragOver(event)"
                                     ondragleave="handleDragLeave(event)"
                                     ondrop="handleDrop(event, 'left')">
                                    <div id="left-pan-items" class="pan-items"></div>
                                    <div class="shelf">Lewa</div>
                                    <div class="shelf-post"></div>
                                </div>
                            </div>

                            <div id="right-pan-assembly" class="pan-assembly">
                                <div id="right-drop-zone"
                                     class="drop-zone"
                                     ondragover="handleDragOver(event)"
                                     ondragleave="handleDragLeave(event)"
                                     ondrop="handleDrop(event, 'right')">
                                    <div id="right-pan-items" class="pan-items"></div>
                                    <div class="shelf">Prawa</div>
                                    <div class="shelf-post"></div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>

                <div class="actions-row">
                    <button class="btn" onclick="clearPan('left')">Wyczyść lewą</button>
                    <button class="btn btn-reset" onclick="resetScale()">Wyczyść obie</button>
                    <button class="btn" onclick="clearPan('right')">Wyczyść prawą</button>
                </div>
            </div>

            <div class="panel">
                <h2 class="library-title">Odważniki i przedmioty</h2>
                <div class="tabs-bar">
                    <button id="tab-weights_small" class="tab-btn active" onclick="switchTab('weights_small')">1 g – 50 g</button>
                    <button id="tab-weights_large" class="tab-btn" onclick="switchTab('weights_large')">100 g – 2 kg</button>
                    <button id="tab-objects" class="tab-btn" onclick="switchTab('objects')">Przedmioty</button>
                </div>

                <div id="palette-items-container" class="items-grid"></div>

                <div class="hint-box">
                    <div class="hint-title">Przelicznik jednostek</div>
                    <div class="hint-grid">
                        <div class="hint-cell"><strong>1 dag</strong> = 10 g</div>
                        <div class="hint-cell"><strong>1 kg</strong> = 100 dag = 1000 g</div>
                        <div class="hint-cell"><strong>1 g</strong> = 1000 mg</div>
                        <div class="hint-cell"><strong>2 kg</strong> = 200 dag = 2000 g</div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <script>
        const ITEM_LIBRARY = [
            { id: 'm1', name: '1 g', category: 'weights_small', massGrams: 1, icon: '⚙️' },
            { id: 'm2', name: '2 g', category: 'weights_small', massGrams: 2, icon: '⚙️' },
            { id: 'm5', name: '5 g', category: 'weights_small', massGrams: 5, icon: '🪙' },
            { id: 'm10', name: '10 g', category: 'weights_small', massGrams: 10, icon: '🪙', sub: '1 dag' },
            { id: 'm20', name: '20 g', category: 'weights_small', massGrams: 20, icon: '⚙️', sub: '2 dag' },
            { id: 'm50', name: '50 g', category: 'weights_small', massGrams: 50, icon: '⚙️', sub: '5 dag' },

            { id: 'm100', name: '100 g', category: 'weights_large', massGrams: 100, icon: '⚖️', sub: '10 dag' },
            { id: 'm200', name: '200 g', category: 'weights_large', massGrams: 200, icon: '⚖️', sub: '20 dag' },
            { id: 'm500', name: '500 g', category: 'weights_large', massGrams: 500, icon: '🧱', sub: '50 dag' },
            { id: 'm1000', name: '1 kg', category: 'weights_large', massGrams: 1000, icon: '⚖️', sub: '100 dag' },
            { id: 'm2000', name: '2 kg', category: 'weights_large', massGrams: 2000, icon: '⚖️', sub: '200 dag' },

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

        const QUIZ_CHALLENGES = [
            {
                title: "Truskawka (20 g)",
                desc: "Dobierz odważnik na lewej szalce, aby zrównoważyć truskawkę.",
                setup: () => {
                    leftPan = [];
                    rightPan = [{ instanceId: Date.now(), item: ITEM_LIBRARY.find(i => i.id === 'o_straw') }];
                }
            },
            {
                title: "Jabłko (150 g)",
                desc: "Zrównoważ jabłko na lewej szalce (np. 100 g + 50 g).",
                setup: () => {
                    leftPan = [];
                    rightPan = [{ instanceId: Date.now(), item: ITEM_LIBRARY.find(i => i.id === 'o3') }];
                }
            },
            {
                title: "Moneta 5 zł (7 g)",
                desc: "Zrównoważ monetę na lewej szalce (np. 5 g + 2 g).",
                setup: () => {
                    leftPan = [];
                    rightPan = [{ instanceId: Date.now(), item: ITEM_LIBRARY.find(i => i.id === 'o2') }];
                }
            },
            {
                title: "Woda 500 ml (500 g)",
                desc: "Zrównoważ butelkę wody na lewej szalce.",
                setup: () => {
                    leftPan = [];
                    rightPan = [{ instanceId: Date.now(), item: ITEM_LIBRARY.find(i => i.id === 'o5') }];
                }
            },
            {
                title: "Kot (4 kg)",
                desc: "Zrównoważ kota (4000 g) na lewej szalce (np. dwa odważniki po 2 kg).",
                setup: () => {
                    leftPan = [];
                    rightPan = [{ instanceId: Date.now(), item: ITEM_LIBRARY.find(i => i.id === 'o8') }];
                }
            }
        ];

        const MAX_PAN_ITEMS = 10;
        let activeTab = 'weights_small';
        let appMode = 'free';
        let currentQuizIndex = 0;
        let leftPan = [];
        let rightPan = [];

        function getTotalMassGrams(panItems) {
            return panItems.reduce((sum, entry) => sum + entry.item.massGrams, 0);
        }

        function renderPanItems(side, items) {
            const container = document.getElementById(`${side}-pan-items`);
            container.innerHTML = '';
            items.forEach((entry) => {
                const el = document.createElement('div');
                el.className = 'placed-chip';
                el.title = 'Kliknij, aby usunąć';
                el.innerHTML = `<span>${entry.item.icon}</span><span>${entry.item.name}</span><span>×</span>`;
                el.onclick = () => removeItemFromPan(side, entry.instanceId);
                container.appendChild(el);
            });
        }

        function updateScaleUI() {
            const leftGrams = getTotalMassGrams(leftPan);
            const rightGrams = getTotalMassGrams(rightPan);
            const diffGrams = rightGrams - leftGrams;

            renderPanItems('left', leftPan);
            renderPanItems('right', rightPan);

            const maxTiltAngle = 15;
            const sensitivity = 400;
            let angle = (diffGrams / sensitivity) * maxTiltAngle;
            angle = Math.max(-maxTiltAngle, Math.min(maxTiltAngle, angle));

            document.getElementById('scale-beam').style.transform = `rotate(${angle}deg)`;
            document.getElementById('scale-needle').style.transform = `rotate(${angle}deg)`;
            document.getElementById('left-pan-assembly').style.transform = `rotate(${-angle}deg)`;
            document.getElementById('right-pan-assembly').style.transform = `rotate(${-angle}deg)`;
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
            const c = QUIZ_CHALLENGES[idx % QUIZ_CHALLENGES.length];
            document.getElementById('quiz-title').innerText = c.title;
            document.getElementById('quiz-desc').innerText = c.desc;
            c.setup();
            updateScaleUI();
        }

        function nextChallenge() {
            currentQuizIndex = (currentQuizIndex + 1) % QUIZ_CHALLENGES.length;
            loadQuizChallenge(currentQuizIndex);
        }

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
    components.html(_WAGA_HTML, height=620, scrolling=True)
