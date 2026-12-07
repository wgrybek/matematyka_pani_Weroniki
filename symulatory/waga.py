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

        /* ===== Tryb „Sklep (cena)”: waga sklepowa + podwójna oś liczbowa ===== */
        .shop-view {
            display: none;
        }

        .shop-view.visible {
            display: block;
        }

        .dnl-buttons {
            display: flex;
            gap: 8px;
            flex-wrap: wrap;
        }

        .mass-table-wrap {
            margin-top: 14px;
            padding-top: 12px;
            border-top: 1px solid #e5e7eb;
        }

        .mass-table-head {
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 8px;
            flex-wrap: wrap;
            margin-bottom: 8px;
        }

        .mass-table-title {
            font-size: 18px;
            font-weight: 700;
            margin: 0;
        }

        .mass-table-scroll {
            overflow-x: auto;
        }

        .mass-table {
            border-collapse: collapse;
            font-size: 18px;
            min-width: 100%;
        }

        .mass-table th,
        .mass-table td {
            border: 1.5px solid #111827;
            padding: 5px 12px;
            text-align: center;
            white-space: nowrap;
        }

        .mass-table th {
            background: #f3f4f6;
            text-align: left;
            font-weight: 700;
        }

        .mass-table td {
            font-weight: 600;
        }

        .mass-table td.ref {
            background: #f0fdf4;
            color: #15803d;
        }

        .mass-table-empty {
            font-size: 15px;
            color: #4b5563;
            margin: 6px 0 0;
        }

        .shop-grid {
            margin-top: 0;
        }

        .shop-stage {
            position: relative;
            background: #ffffff;
            border: 1px solid #d1d5db;
            border-radius: 6px;
            padding: 8px;
        }

        .shop-stage.drag-over {
            background: rgba(17, 24, 39, 0.06);
            outline: 2px dashed #111827;
        }

        .shop-scale-svg {
            display: block;
            width: 100%;
            max-width: 480px;
            height: auto;
            margin: 0 auto;
        }

        .shop-bag {
            cursor: pointer;
        }

        .shop-bag:hover path {
            fill: #e5e7eb;
        }

        .bag-row {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(112px, 1fr));
            gap: 8px;
            margin-top: 12px;
        }

        .shop-hint {
            font-size: 14px;
            color: #4b5563;
            margin: 8px 0 0;
        }

        .q-row {
            padding: 10px 0;
            border-bottom: 1px solid #e5e7eb;
        }

        .q-text {
            font-size: 18px;
            font-weight: 600;
            margin-bottom: 6px;
        }

        .q-line {
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .q-input {
            width: 110px;
            font-size: 20px;
            font-weight: 600;
            padding: 4px 8px;
            border: 1.5px solid #111827;
            border-radius: 5px;
            text-align: right;
            background: #ffffff;
            color: #111827;
            user-select: text;
        }

        .q-input.ok {
            border-color: #16a34a;
            background: #f0fdf4;
        }

        .q-input.bad {
            border-color: #dc2626;
            background: #fef2f2;
        }

        .q-input.shown {
            border-color: #9ca3af;
            background: #f3f4f6;
            color: #4b5563;
        }

        .q-unit {
            font-size: 18px;
            font-weight: 600;
        }

        .q-status {
            min-width: 22px;
            font-size: 20px;
            font-weight: 700;
        }

        .q-status.ok {
            color: #16a34a;
        }

        .q-status.bad {
            color: #dc2626;
        }

        .easy-label {
            display: flex;
            align-items: center;
            gap: 6px;
            font-size: 15px;
            margin-top: 12px;
            cursor: pointer;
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
                <button id="btn-mode-shop" class="mode-btn" onclick="setAppMode('shop')">Sklep (cena)</button>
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

        <div id="balance-view" class="layout-grid">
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

        <!-- ===== Tryb „Sklep (cena)” ===== -->
        <div id="shop-view" class="shop-view">
            <div class="layout-grid shop-grid">
                <div class="panel">
                    <div id="shop-products" class="tabs-bar"></div>

                    <div id="shop-stage" class="shop-stage"
                         ondragover="handleDragOver(event)"
                         ondragleave="handleDragLeave(event)"
                         ondrop="handleShopDrop(event)">
                        <div id="shop-toast" class="toast">Komunikat</div>
                        <svg class="shop-scale-svg" viewBox="0 0 480 270">
                            <!-- korpus wagi -->
                            <rect x="50" y="146" width="380" height="108" rx="5" fill="#cbd5e1" stroke="#111827" stroke-width="2" />
                            <rect x="50" y="146" width="380" height="14" fill="#94a3b8" stroke="#111827" stroke-width="2" />
                            <!-- szalka -->
                            <rect x="28" y="134" width="424" height="12" rx="6" fill="#f3f4f6" stroke="#111827" stroke-width="1.8" />
                            <!-- torebki na szalce -->
                            <g id="shop-bags"></g>
                            <!-- wyświetlacz -->
                            <rect x="78" y="180" width="324" height="56" rx="7" fill="#111827" />
                            <rect x="90" y="189" width="156" height="38" rx="5" fill="#ffffff" />
                            <rect x="256" y="189" width="134" height="38" rx="5" fill="#ffffff" />
                            <text id="shop-display-price" x="236" y="217" text-anchor="end" font-size="27" font-weight="700" fill="#111827" font-family="'EB Garamond', Georgia, serif">0,00 zł</text>
                            <text id="shop-display-mass" x="380" y="217" text-anchor="end" font-size="27" font-weight="700" fill="#111827" font-family="'EB Garamond', Georgia, serif">0 kg</text>
                        </svg>
                    </div>

                    <div id="shop-bag-row" class="bag-row"></div>
                    <p class="shop-hint">Przeciągnij torebkę lub paczkę na wagę albo kliknij „+ na wagę”. Kliknięcie torebki na szalce zdejmuje ją.</p>

                    <div class="actions-row">
                        <button class="btn" onclick="clearShopScale()">↺ Zdejmij wszystko</button>
                    </div>

                    <div class="mass-table-wrap">
                        <div class="mass-table-head">
                            <h3 class="mass-table-title">Tabelka: masa i cena</h3>
                            <div class="dnl-buttons">
                                <button class="btn" onclick="saveToTable()">✏️ Zapisz w tabelce</button>
                                <button class="btn" onclick="clearTable()">🧽 Wyczyść tabelkę</button>
                            </div>
                        </div>
                        <div id="mass-table-box" class="mass-table-scroll"></div>
                    </div>
                </div>

                <div class="panel">
                    <h2 class="library-title">Pytania</h2>
                    <div id="shop-questions"></div>
                    <div class="actions-row">
                        <button class="btn" onclick="newShopRound()">↻ Nowa cena i pytania</button>
                        <button class="btn" onclick="revealAnswers()">Pokaż odpowiedzi</button>
                    </div>
                    <label class="easy-label">
                        <input type="checkbox" id="easy-prices" onchange="newShopRound()">
                        Cena za 1 kg w pełnych złotych (łatwiej)
                    </label>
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
            ['free', 'quiz', 'shop'].forEach(m => {
                document.getElementById(`btn-mode-${m}`).classList.toggle('active', mode === m);
            });
            const quizBox = document.getElementById('quiz-box');
            document.getElementById('balance-view').style.display = (mode === 'shop') ? 'none' : '';
            document.getElementById('shop-view').classList.toggle('visible', mode === 'shop');
            if (mode === 'shop') {
                quizBox.classList.remove('visible');
                startShop();
            } else if (mode === 'quiz') {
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

        // ===================================================================
        // Tryb „Sklep (cena)”: waga sklepowa z ceną, tabelka masa–cena
        // i pytania o cenę. Masy liczymy w dziesiątych
        // częściach kg, a ceny w groszach (liczby całkowite), żeby nie było
        // błędów zaokrągleń.
        // ===================================================================
        // packs: gotowe paczki przedmiotów (nazwa + masa w 0,1 kg), wszystkie lżejsze niż 1 kg
        const SHOP_PRODUCTS = [
            { id: 'cukierki',   name: 'Zielone cukierki', icon: '🍬', minZl: 12, maxZl: 28,
              packs: [{ name: '30 cukierków', tenths: 3 }, { name: '40 cukierków', tenths: 4 }, { name: '60 cukierków', tenths: 6 }] },
            { id: 'jablka',     name: 'Jabłka',           icon: '🍎', minZl: 3,  maxZl: 9,
              packs: [{ name: '2 jabłka', tenths: 4 }, { name: '3 jabłka', tenths: 6 }, { name: '4 jabłka', tenths: 8 }] },
            { id: 'pomarancze', name: 'Pomarańcze',       icon: '🍊', minZl: 4,  maxZl: 10,
              packs: [{ name: '2 pomarańcze', tenths: 4 }, { name: '3 pomarańcze', tenths: 6 }, { name: '4 pomarańcze', tenths: 8 }] },
            { id: 'truskawki',  name: 'Truskawki',        icon: '🍓', minZl: 10, maxZl: 24,
              packs: [{ name: '10 truskawek', tenths: 2 }, { name: '20 truskawek', tenths: 4 }, { name: '30 truskawek', tenths: 6 }] },
            { id: 'winogrona',  name: 'Winogrona',        icon: '🍇', minZl: 9,  maxZl: 20,
              packs: [{ name: 'mała kiść', tenths: 3 }, { name: 'średnia kiść', tenths: 5 }, { name: 'duża kiść', tenths: 7 }] },
            { id: 'orzechy',    name: 'Orzechy',          icon: '🥜', minZl: 24, maxZl: 38,
              packs: [{ name: '20 orzechów', tenths: 2 }, { name: '40 orzechów', tenths: 4 }, { name: '60 orzechów', tenths: 6 }] },
            { id: 'ser',        name: 'Ser',              icon: '🧀', minZl: 18, maxZl: 32,
              packs: [{ name: 'mały kawałek', tenths: 3 }, { name: 'kawałek', tenths: 4 }, { name: 'duży kawałek', tenths: 7 }] },
        ];
        const SHOP_BAG_TENTHS = [1, 2, 3, 5];       // zwykłe torebki: 0,1 · 0,2 · 0,3 · 0,5 kg (bez pełnego kilograma)
        const SHOP_MAX_TENTHS = 30;                 // waga do 3 kg (i oś liczbowa do 3 kg)
        const SHOP_MAX_BAGS = 10;

        const shop = {
            product: SHOP_PRODUCTS[0],
            unitCents: 0,        // cena za 1 kg w groszach
            bags: [],            // torebki i paczki na wadze: { id, tenths, label }
            cards: [],           // karty do wyboru pod wagą: { tenths, name, sub }
            marks: [],           // masy zapisane w tabelce (w 0,1 kg)
            questions: [],
            unitKnown: false,    // cena za 1 kg odgadnięta albo pokazana → w tabelce pojawia się kolumna 1 kg
            started: false
        };

        function randInt(a, b) {
            return a + Math.floor(Math.random() * (b - a + 1));
        }

        function fmtTenths(t) {
            return String(t / 10).replace('.', ',');
        }

        function fmtMoney(cents) {
            return (cents / 100).toFixed(2).replace('.', ',');
        }

        function shopTotalTenths() {
            return shop.bags.reduce((sum, b) => sum + b.tenths, 0);
        }

        function shopCostCents(tenths) {
            return Math.round(shop.unitCents * tenths / 10);
        }

        function svgEl(name, attrs, text) {
            const el = document.createElementNS('http://www.w3.org/2000/svg', name);
            Object.keys(attrs || {}).forEach(k => el.setAttribute(k, attrs[k]));
            if (text !== undefined) el.textContent = text;
            return el;
        }

        function showShopToast(msg) {
            const toast = document.getElementById('shop-toast');
            toast.textContent = msg;
            toast.classList.add('show');
            setTimeout(() => toast.classList.remove('show'), 2200);
        }

        function startShop() {
            if (!shop.started) {
                shop.started = true;
                renderShopProducts();
                renderShopBagRow();
                newShopRound();
            } else {
                updateShopUI();
            }
        }

        function renderShopProducts() {
            const box = document.getElementById('shop-products');
            box.innerHTML = '';
            SHOP_PRODUCTS.forEach(p => {
                const btn = document.createElement('button');
                btn.className = 'tab-btn' + (p.id === shop.product.id ? ' active' : '');
                btn.innerText = `${p.icon} ${p.name}`;
                btn.onclick = () => selectShopProduct(p.id);
                box.appendChild(btn);
            });
        }

        function selectShopProduct(id) {
            shop.product = SHOP_PRODUCTS.find(p => p.id === id) || SHOP_PRODUCTS[0];
            renderShopProducts();
            renderShopBagRow();
            newShopRound();
        }

        function renderShopBagRow() {
            const row = document.getElementById('shop-bag-row');
            row.innerHTML = '';
            shop.cards = SHOP_BAG_TENTHS.map(t => ({ tenths: t, name: `${fmtTenths(t)} kg`, sub: '' }))
                .concat((shop.product.packs || []).map(p => ({ tenths: p.tenths, name: p.name, sub: `${fmtTenths(p.tenths)} kg` })));
            shop.cards.forEach((c, idx) => {
                const card = document.createElement('div');
                card.className = 'item-card';
                card.draggable = true;
                card.ondragstart = (e) => e.dataTransfer.setData('text/plain', `card:${idx}`);
                card.innerHTML = `
                    <div>
                        <div class="item-icon">${shop.product.icon}</div>
                        <div class="item-name">${c.name}</div>
                        ${c.sub ? `<div class="item-sub">${c.sub}</div>` : ''}
                    </div>
                    <div class="item-btns">
                        <button class="add-btn" onclick="addShopCard(${idx})">+ na wagę</button>
                    </div>
                `;
                row.appendChild(card);
            });
        }

        function addShopCard(idx) {
            const c = shop.cards[idx];
            if (c) addShopBag(c.tenths, c.name);
        }

        function addShopBag(tenths, label) {
            if (shop.bags.length >= SHOP_MAX_BAGS) {
                showShopToast(`Na wadze mieści się najwyżej ${SHOP_MAX_BAGS} torebek.`);
                return;
            }
            if (shopTotalTenths() + tenths > SHOP_MAX_TENTHS) {
                showShopToast(`Waga udźwignie najwyżej ${fmtTenths(SHOP_MAX_TENTHS)} kg.`);
                return;
            }
            shop.bags.push({ id: Date.now() + Math.random(), tenths, label: label || `${fmtTenths(tenths)} kg` });
            updateShopUI();
        }

        function removeShopBag(id) {
            shop.bags = shop.bags.filter(b => b.id !== id);
            updateShopUI();
        }

        function clearShopScale() {
            shop.bags = [];
            updateShopUI();
        }

        function handleShopDrop(e) {
            e.preventDefault();
            e.currentTarget.classList.remove('drag-over');
            const data = e.dataTransfer.getData('text/plain') || '';
            if (data.startsWith('card:')) addShopCard(parseInt(data.slice(5), 10));
        }

        function drawShopBags() {
            const g = document.getElementById('shop-bags');
            g.innerHTML = '';
            const n = shop.bags.length;
            const frontCount = Math.min(n, 5);
            const backCount = n - frontCount;
            const scale = n <= 3 ? 1.25 : 1;

            function place(bag, idx, count, dx, sc) {
                const x = 240 + dx + (idx - (count - 1) / 2) * 72;
                const bagG = svgEl('g', { class: 'shop-bag', transform: `translate(${x.toFixed(1)} 134) scale(${sc})` });
                bagG.appendChild(svgEl('title', {}, `${bag.label} (${fmtTenths(bag.tenths)} kg) — kliknij, aby zdjąć`));
                bagG.appendChild(svgEl('path', {
                    d: 'M -17 0 C -23 -9 -22 -24 -9 -31 L -11 -39 L 11 -39 L 9 -31 C 22 -24 23 -9 17 0 Z',
                    fill: '#ffffff', stroke: '#4b5563', 'stroke-width': '1.4'
                }));
                bagG.appendChild(svgEl('line', { x1: -9, y1: -31, x2: 9, y2: -31, stroke: '#4b5563', 'stroke-width': '1.4' }));
                bagG.appendChild(svgEl('text', { x: 0, y: -14, 'text-anchor': 'middle', 'font-size': 17 }, shop.product.icon));
                bagG.appendChild(svgEl('text', {
                    x: 0, y: -3, 'text-anchor': 'middle', 'font-size': 10.5, 'font-weight': 700,
                    fill: '#111827', 'font-family': "'EB Garamond', Georgia, serif"
                }, fmtTenths(bag.tenths)));
                bagG.onclick = () => removeShopBag(bag.id);
                g.appendChild(bagG);
            }

            // szalka jest płaska: tylny rząd (powyżej 5 torebek) stoi w prześwitach między przednimi (dla nieparzystej liczby przesunięty o pół odstępu) i jest rysowany pierwszy
            shop.bags.slice(5).forEach((bag, i) => place(bag, i, backCount, backCount % 2 === 1 ? 36 : 0, scale * 0.9));
            shop.bags.slice(0, 5).forEach((bag, i) => place(bag, i, frontCount, 0, scale));
        }

        function drawTable() {
            const box = document.getElementById('mass-table-box');
            const cols = new Map();
            shop.marks.forEach(t => cols.set(t, false));
            if (shop.unitKnown && !cols.has(10)) cols.set(10, true);   // 1 kg podpowiada się po poznaniu ceny
            if (cols.size === 0) {
                box.innerHTML = '<p class="mass-table-empty">Tabelka jest pusta: połóż torebki na wadze i kliknij „Zapisz w tabelce”.</p>';
                return;
            }
            const sorted = Array.from(cols.keys()).sort((a, b) => a - b);
            const cls = t => cols.get(t) ? ' class="ref"' : '';
            box.innerHTML = '<table class="mass-table">'
                + '<tr><th>masa (kg)</th>' + sorted.map(t => `<td${cls(t)}>${fmtTenths(t)}</td>`).join('') + '</tr>'
                + '<tr><th>cena (zł)</th>' + sorted.map(t => `<td${cls(t)}>${fmtMoney(shopCostCents(t))}</td>`).join('') + '</tr>'
                + '</table>';
        }

        function saveToTable() {
            const t = shopTotalTenths();
            if (t <= 0) {
                showShopToast('Połóż coś na wadze, a potem zapisz.');
                return;
            }
            if (!shop.marks.includes(t)) shop.marks.push(t);
            drawTable();
        }

        function clearTable() {
            shop.marks = [];
            drawTable();
        }

        function updateShopUI() {
            const total = shopTotalTenths();
            document.getElementById('shop-display-price').textContent = `${fmtMoney(shopCostCents(total))} zł`;
            document.getElementById('shop-display-mass').textContent = `${fmtTenths(total)} kg`;
            drawShopBags();
            drawTable();
        }

        // ----- pytania -----
        function buildShopQuestions() {
            const u = shop.unitCents;
            const a = randInt(2, 9);                                        // np. 0,7 kg
            let b;
            do { b = randInt(11, 29); } while (b % 10 === 0);               // np. 1,9 kg
            let k;
            do { k = randInt(11, 29); } while (k % 10 === 0 || k === b);    // masa dla pytania „ile kg”
            shop.questions = [
                { text: 'Cena za 1 kg?', unit: 'zł', type: 'money', answer: u },
                { text: `Ile kosztuje ${fmtTenths(a)} kg?`, unit: 'zł', type: 'money', answer: Math.round(u * a / 10) },
                { text: `Ile kosztuje ${fmtTenths(b)} kg?`, unit: 'zł', type: 'money', answer: Math.round(u * b / 10) },
                { text: `Ile kilogramów kupisz za ${fmtMoney(Math.round(u * k / 10))} zł?`, unit: 'kg', type: 'kg', answer: k },
            ];
            shop.questions.forEach(q => { q.state = ''; });
        }

        function answerText(q) {
            return q.type === 'money' ? fmtMoney(q.answer) : fmtTenths(q.answer);
        }

        function renderShopQuestions() {
            const box = document.getElementById('shop-questions');
            box.innerHTML = '';
            shop.questions.forEach((q, i) => {
                const row = document.createElement('div');
                row.className = 'q-row';
                row.innerHTML = `
                    <div class="q-text">${i + 1}. ${q.text}</div>
                    <div class="q-line">
                        <input id="q-in-${i}" class="q-input" type="text" inputmode="decimal" autocomplete="off"
                               onkeydown="if (event.key === 'Enter') checkQuestion(${i})">
                        <span class="q-unit">${q.unit}</span>
                        <button class="btn" onclick="checkQuestion(${i})">Sprawdź</button>
                        <span id="q-st-${i}" class="q-status"></span>
                    </div>
                `;
                box.appendChild(row);
            });
        }

        function setQuestionState(i, state) {
            const q = shop.questions[i];
            q.state = state;
            const inp = document.getElementById(`q-in-${i}`);
            const st = document.getElementById(`q-st-${i}`);
            inp.className = 'q-input' + (state ? ` ${state}` : '');
            inp.disabled = (state === 'ok' || state === 'shown');
            st.className = 'q-status' + ((state === 'ok' || state === 'bad') ? ` ${state}` : '');
            st.textContent = state === 'ok' ? '✓' : state === 'bad' ? '✗' : state === 'shown' ? '💡' : '';
        }

        function parseAnswer(text) {
            const s = String(text).trim().replace(',', '.');
            return /^\d+(\.\d+)?$/.test(s) ? parseFloat(s) : null;
        }

        function isAnswerCorrect(q, value) {
            if (value === null) return false;
            return q.type === 'money'
                ? Math.abs(value * 100 - q.answer) < 1e-6
                : Math.abs(value * 10 - q.answer) < 1e-6;
        }

        function checkQuestion(i) {
            const q = shop.questions[i];
            if (q.state === 'ok' || q.state === 'shown') return;
            const inp = document.getElementById(`q-in-${i}`);
            if (inp.value.trim() === '') return;
            const ok = isAnswerCorrect(q, parseAnswer(inp.value));
            setQuestionState(i, ok ? 'ok' : 'bad');
            if (ok && q.type === 'money' && i === 0) {
                shop.unitKnown = true;
                drawTable();
            }
            if (ok && shop.questions.every(x => x.state === 'ok')) launchConfetti();
        }

        function revealAnswers() {
            shop.questions.forEach((q, i) => {
                if (q.state === 'ok') return;
                document.getElementById(`q-in-${i}`).value = answerText(q);
                setQuestionState(i, 'shown');
            });
            shop.unitKnown = true;
            drawTable();
        }

        function newShopRound() {
            const p = shop.product;
            if (document.getElementById('easy-prices').checked) {
                shop.unitCents = randInt(p.minZl, p.maxZl) * 100;          // pełne złote
            } else {
                let n;
                do { n = randInt(p.minZl * 10, p.maxZl * 10); } while (n % 10 === 0);
                shop.unitCents = n * 10;                                    // dziesiątki groszy, np. 8,20 zł
            }
            shop.bags = [];
            shop.marks = [];
            shop.unitKnown = false;
            buildShopQuestions();
            renderShopQuestions();
            updateShopUI();
        }

        // Ramka Streamlita ma stałą wysokość — dopasuj ją do treści (gdy przeglądarka na to pozwala)
        function resizeFrame() {
            try {
                const box = document.querySelector('.sheet-box');
                if (window.frameElement && box) {
                    window.frameElement.style.height = (Math.ceil(box.getBoundingClientRect().height) + 36) + 'px';
                }
            } catch (e) { /* bez zmiany wysokości — zostaje przewijanie */ }
        }
        if (typeof ResizeObserver !== 'undefined') {
            new ResizeObserver(resizeFrame).observe(document.querySelector('.sheet-box'));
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
