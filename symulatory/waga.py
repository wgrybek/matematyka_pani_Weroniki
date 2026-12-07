import streamlit as st
import streamlit.components.v1 as components

_WAGA_HTML = r"""<!DOCTYPE html>
<html lang="pl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Nowa Interaktywna Waga Metryczna</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Cinzel:wght@600;700;800&family=Orbitron:wght@500;700;900&display=swap" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/canvas-confetti@1.6.0/dist/confetti.browser.min.js"></script>

    <script>
        tailwind.config = {
            theme: {
                extend: {
                    fontFamily: {
                        display: ['Fredoka', 'sans-serif'],
                        body: ['Plus Jakarta Sans', 'sans-serif'],
                        lab: ['Orbitron', 'sans-serif'],
                        brass: ['Cinzel', 'serif'],
                    }
                }
            }
        }
    </script>

    <style>
        body {
            font-family: 'Plus Jakarta Sans', sans-serif;
            min-height: 100vh;
            user-select: none;
            transition: background 0.5s ease;
        }

        .scale-beam-container {
            transition: transform 0.65s cubic-bezier(0.34, 1.25, 0.64, 1);
            transform-origin: 50% 40px;
        }

        .pan-counter-rotate {
            transition: transform 0.65s cubic-bezier(0.34, 1.25, 0.64, 1);
            transform-origin: 50% 0px;
        }

        .glass-card {
            background: rgba(255, 255, 255, 0.90);
            backdrop-filter: blur(14px);
            border: 1px solid rgba(255, 255, 255, 0.8);
            transition: all 0.4s ease;
        }

        /* 1. MOTYW LABORATORYJNY (LAB) */
        body.theme-lab {
            background: radial-gradient(circle at 50% 20%, #0f172a 0%, #020617 100%);
            color: #f8fafc;
        }
        body.theme-lab .glass-card {
            background: rgba(15, 23, 42, 0.85);
            border-color: rgba(56, 189, 248, 0.25);
            box-shadow: 0 0 25px rgba(14, 165, 233, 0.1);
            color: #f8fafc;
        }
        body.theme-lab .scale-stage {
            background: linear-gradient(180deg, rgba(30, 41, 59, 0.6) 0%, rgba(15, 23, 42, 0.9) 100%);
            border: 1px solid rgba(56, 189, 248, 0.3);
            box-shadow: inset 0 0 30px rgba(14, 165, 233, 0.15);
        }
        body.theme-lab .pillar-stem {
            background: linear-gradient(180deg, #38bdf8 0%, #0284c7 50%, #0f172a 100%);
            box-shadow: 0 0 15px rgba(56, 189, 248, 0.4);
        }
        body.theme-lab .pillar-base {
            background: linear-gradient(180deg, #1e293b 0%, #0f172a 100%);
            border: 1px solid #38bdf8;
            box-shadow: 0 0 20px rgba(56, 189, 248, 0.3);
        }
        body.theme-lab .beam-bar {
            background: linear-gradient(90deg, #0284c7 0%, #38bdf8 50%, #0284c7 100%);
            box-shadow: 0 0 15px rgba(56, 189, 248, 0.6);
            border: 1px solid #7dd3fc;
        }
        body.theme-lab .shelf-platform {
            background: linear-gradient(180deg, #334155 0%, #1e293b 70%, #0f172a 100%);
            border-color: #38bdf8;
            box-shadow: 0 4px 15px rgba(14, 165, 233, 0.4);
        }

        /* 2. MOTYW VINTAGE MOSIĄDZ (BRASS) */
        body.theme-brass {
            background: radial-gradient(circle at 50% 30%, #2e1065 0%, #1e1b4b 40%, #0f172a 100%);
            color: #fef3c7;
        }
        body.theme-brass .glass-card {
            background: rgba(45, 26, 12, 0.88);
            border-color: rgba(217, 119, 6, 0.4);
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5);
            color: #fef3c7;
        }
        body.theme-brass .scale-stage {
            background: linear-gradient(180deg, rgba(69, 26, 3, 0.9) 0%, rgba(30, 11, 2, 0.95) 100%);
            border: 2px solid #b45309;
            box-shadow: inset 0 0 40px rgba(0, 0, 0, 0.8), 0 10px 25px rgba(0, 0, 0, 0.5);
        }
        body.theme-brass .pillar-stem {
            background: linear-gradient(90deg, #b45309 0%, #f59e0b 50%, #78350f 100%);
            box-shadow: 0 4px 10px rgba(0,0,0,0.5);
        }
        body.theme-brass .pillar-base {
            background: linear-gradient(180deg, #78350f 0%, #451a03 100%);
            border: 2px solid #f59e0b;
            box-shadow: 0 8px 20px rgba(0,0,0,0.6);
        }
        body.theme-brass .beam-bar {
            background: linear-gradient(90deg, #92400e 0%, #fef08a 50%, #92400e 100%);
            border: 1px solid #fef08a;
            box-shadow: 0 4px 12px rgba(245, 158, 11, 0.4);
        }
        body.theme-brass .shelf-platform {
            background: linear-gradient(180deg, #fef08a 0%, #d97706 60%, #78350f 100%);
            border-color: #fffbeb;
            box-shadow: 0 6px 14px rgba(0,0,0,0.5);
        }

        /* 3. MOTYW SZKOLNY / DLA DZIECI (SCHOOL) */
        body.theme-school {
            background: linear-gradient(135deg, #e2e8f0 0%, #f1f5f9 50%, #e2e8f0 100%);
            color: #0f172a;
        }
        body.theme-school .glass-card {
            background: rgba(255, 255, 255, 0.96);
            border-color: #cbd5e1;
            box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.08);
            color: #0f172a;
        }
        body.theme-school .scale-stage {
            background: #ffffff;
            border: 2px solid #cbd5e1;
            box-shadow: 0 10px 25px rgba(0, 0, 0, 0.05);
        }
        body.theme-school .pillar-stem {
            background: linear-gradient(180deg, #475569 0%, #1e293b 100%);
        }
        body.theme-school .pillar-base {
            background: linear-gradient(180deg, #334155 0%, #0f172a 100%);
            border-top: 3px solid #0284c7;
        }
        body.theme-school .beam-bar {
            background: linear-gradient(90deg, #d97706 0%, #f59e0b 50%, #d97706 100%);
            border: 2px solid #b45309;
            box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        }
        body.theme-school .shelf-platform {
            background: linear-gradient(180deg, #0284c7 0%, #0369a1 100%);
            border-color: #ffffff;
            box-shadow: 0 4px 10px rgba(0,0,0,0.15);
        }

        body.theme-school .text-sky-400 { color: #0284c7 !important; }
        body.theme-school .text-sky-300 { color: #0369a1 !important; }
        body.theme-school .text-indigo-400 { color: #4338ca !important; }
        body.theme-school .text-indigo-300 { color: #3730a3 !important; }
        body.theme-school .opacity-60, body.theme-school .opacity-70, body.theme-school .opacity-75 { opacity: 0.9 !important; color: #334155 !important; }

        body.theme-school .bg-black\/10, body.theme-school .bg-black\/20 {
            background-color: #f1f5f9 !important;
            border-color: #cbd5e1 !important;
            color: #0f172a !important;
        }
        body.theme-school .border-white\/10, body.theme-school .border-white\/20 {
            border-color: #cbd5e1 !important;
        }

        body.theme-school .palette-card {
            background-color: #f8fafc !important;
            border-color: #cbd5e1 !important;
            color: #0f172a !important;
        }
        body.theme-school .palette-card:hover {
            border-color: #0284c7 !important;
            box-shadow: 0 4px 12px rgba(2, 132, 199, 0.15) !important;
        }
        body.theme-school .btn-add-left {
            background-color: #e0f2fe !important;
            color: #0369a1 !important;
            border-color: #7dd3fc !important;
        }
        body.theme-school .btn-add-left:hover {
            background-color: #bae6fd !important;
        }
        body.theme-school .btn-add-right {
            background-color: #e0e7ff !important;
            color: #4338ca !important;
            border-color: #a5b4fc !important;
        }
        body.theme-school .btn-add-right:hover {
            background-color: #c7d2fe !important;
        }

        .needle-transition {
            transition: transform 0.65s cubic-bezier(0.34, 1.25, 0.64, 1);
            transform-origin: 50% 90%;
        }
        body.theme-school .scale-string {
            stroke: #475569;
        }

        .drag-over {
            box-shadow: 0 0 0 4px #38bdf8, 0 10px 20px rgba(56, 189, 248, 0.3) !important;
            transform: scale(1.02);
        }

        @keyframes popIn {
            0% { transform: translateY(-15px) scale(0.7); opacity: 0; }
            70% { transform: translateY(3px) scale(1.05); }
            100% { transform: translateY(0) scale(1); opacity: 1; }
        }
        .animate-pop {
            animation: popIn 0.35s cubic-bezier(0.175, 0.885, 0.32, 1.275) forwards;
        }

        ::-webkit-scrollbar { width: 6px; height: 6px; }
        ::-webkit-scrollbar-track { background: transparent; }
        ::-webkit-scrollbar-thumb { background: rgba(148, 163, 184, 0.5); border-radius: 8px; }
    </style>
</head>
<body class="theme-lab p-2 sm:p-4 lg:p-6 flex flex-col min-h-screen">

    <header class="max-w-7xl mx-auto w-full glass-card rounded-3xl p-4 mb-4 shadow-sm flex flex-col md:flex-row items-center justify-between gap-4">
        <div class="flex items-center gap-3">
            <div class="w-12 h-12 bg-gradient-to-tr from-sky-500 via-indigo-500 to-amber-500 rounded-2xl flex items-center justify-center text-white shadow-md text-2xl">
                ⚖️
            </div>
            <div>
                <h1 class="font-display text-xl sm:text-2xl font-bold leading-tight flex items-center gap-2">
                    Nowa Interaktywna Waga Metryczna
                </h1>
                <p class="text-xs sm:text-sm opacity-75 font-medium">Model fizyczny wagi szalkowej • Stylizacje wizualne • Pełny system metryczny</p>
            </div>
        </div>

        <div class="flex items-center flex-wrap gap-2">
            <div class="bg-black/10 backdrop-blur-md p-1 rounded-2xl flex items-center text-xs font-semibold border border-white/20">
                <button id="btn-mode-free" onclick="setAppMode('free')" class="px-3.5 py-1.5 rounded-xl transition-all duration-200 bg-white text-slate-900 font-bold shadow-sm">
                    🧪 Swobodny Eksperyment
                </button>
                <button id="btn-mode-quiz" onclick="setAppMode('quiz')" class="px-3.5 py-1.5 rounded-xl transition-all duration-200 opacity-70 hover:opacity-100">
                    🎯 Wyzwania i Zadań
                </button>
            </div>

            <button id="btn-sound" onclick="toggleSound()" class="w-10 h-10 rounded-2xl bg-white/10 hover:bg-white/20 flex items-center justify-center transition border border-white/20 text-lg" title="Włącz / wyłącz dźwięk">
                🔊
            </button>
        </div>
    </header>

    <div id="quiz-banner" class="max-w-7xl mx-auto w-full mb-4 hidden">
        <div class="bg-gradient-to-r from-amber-500 via-orange-500 to-amber-600 rounded-2xl p-4 text-white shadow-lg flex flex-col sm:flex-row items-center justify-between gap-4 border border-amber-300/40">
            <div class="flex items-center gap-3">
                <span class="text-3xl">🏆</span>
                <div>
                    <div class="text-[11px] font-bold uppercase tracking-wider text-amber-200">Zadanie Matematyczno-Fizyczne</div>
                    <div id="quiz-title" class="font-display text-lg font-bold">Zrównoważ masę na wadze!</div>
                    <p id="quiz-desc" class="text-xs sm:text-sm text-amber-100">Umieść odpowiednie odważniki metryczne, aby doprowadzić obie szalki do idealnej równowagi.</p>
                </div>
            </div>
            <div class="flex items-center gap-2 shrink-0">
                <button onclick="nextChallenge()" class="px-4 py-2 bg-white text-orange-600 rounded-xl font-bold text-xs shadow hover:bg-orange-50 transition">
                    Następne wyzwanie ➔
                </button>
            </div>
        </div>
    </div>

    <main class="max-w-7xl mx-auto w-full grid grid-cols-1 lg:grid-cols-12 gap-6 flex-1">
        <section class="lg:col-span-7 flex flex-col gap-4">
            <div class="glass-card rounded-3xl p-4 sm:p-6 shadow-md flex flex-col items-center justify-between min-h-[500px] relative overflow-hidden">
                <div class="w-full flex flex-col sm:flex-row items-center justify-between gap-3 mb-2 z-10 pb-3 border-b border-white/10">
                    <div class="text-xs font-bold uppercase tracking-wider opacity-70 flex items-center gap-1.5">
                        🎨 Styl Wagi:
                    </div>

                    <div class="grid grid-cols-3 gap-1.5 w-full sm:w-auto text-xs font-bold p-1 bg-black/20 rounded-2xl border border-white/10">
                        <button id="theme-btn-lab" onclick="setTheme('lab')" class="px-3 py-1.5 rounded-xl transition flex items-center justify-center gap-1.5 bg-sky-500 text-white shadow">
                            🔬 Lab
                        </button>
                        <button id="theme-btn-brass" onclick="setTheme('brass')" class="px-3 py-1.5 rounded-xl transition flex items-center justify-center gap-1.5 opacity-70 hover:opacity-100">
                            🏛️ Mosiądz
                        </button>
                        <button id="theme-btn-school" onclick="setTheme('school')" class="px-3 py-1.5 rounded-xl transition flex items-center justify-center gap-1.5 opacity-70 hover:opacity-100">
                            🎨 Szkolna
                        </button>
                    </div>
                </div>

                <div class="w-full flex items-center justify-between my-1 z-10 text-xs">
                    <div class="flex items-center gap-2 bg-black/20 px-3.5 py-1.5 rounded-xl border border-white/10 shadow-sm backdrop-blur-md">
                        <span id="status-dot" class="w-3 h-3 rounded-full bg-emerald-400 animate-pulse"></span>
                        <span id="scale-status-text" class="font-display font-bold">Idealna Równowaga</span>
                    </div>

                    <div class="bg-black/20 px-3.5 py-1.5 rounded-xl font-semibold border border-white/10 shadow-sm backdrop-blur-md whitespace-nowrap">
                        Różnica mas: <span id="mass-diff-val" class="font-bold text-sky-400 whitespace-nowrap">0 g</span>
                    </div>
                </div>

                <div class="w-full relative flex flex-col items-center justify-center my-auto py-10 scale-stage rounded-3xl transition-all duration-500 min-h-[360px]">
                    <div id="toast-notification" class="absolute top-3 z-50 bg-rose-600 text-white font-bold text-xs px-4 py-2 rounded-2xl shadow-xl transition-all duration-300 opacity-0 pointer-events-none flex items-center gap-2 border border-rose-300">
                        ⚠️ Limit 10 obiektów na szalce!
                    </div>

                    <div class="absolute top-4 z-10 flex flex-col items-center pointer-events-none">
                        <svg class="w-40 h-20" viewBox="0 0 120 60">
                            <path d="M 15 55 A 45 45 0 0 1 105 55" fill="none" stroke="currentColor" stroke-opacity="0.25" stroke-width="6" stroke-linecap="round"/>
                            <line x1="60" y1="10" x2="60" y2="22" stroke="#10b981" stroke-width="3.5" stroke-linecap="round"/>
                            <line x1="38" y1="20" x2="42" y2="28" stroke="currentColor" stroke-opacity="0.5" stroke-width="2"/>
                            <line x1="82" y1="20" x2="78" y2="28" stroke="currentColor" stroke-opacity="0.5" stroke-width="2"/>
                            <line x1="20" y1="38" x2="27" y2="42" stroke="currentColor" stroke-opacity="0.5" stroke-width="2"/>
                            <line x1="100" y1="38" x2="93" y2="42" stroke="currentColor" stroke-opacity="0.5" stroke-width="2"/>
                        </svg>
                    </div>

                    <div class="absolute bottom-6 z-0 flex flex-col items-center">
                        <div class="w-12 h-44 pillar-stem rounded-t-lg transition-all duration-500"></div>
                        <div class="w-48 h-8 pillar-base rounded-2xl shadow-xl transition-all duration-500"></div>
                    </div>

                    <div id="scale-beam" class="w-full max-w-[560px] relative z-10 scale-beam-container mt-12">
                        <div class="w-full h-4 rounded-full beam-bar relative flex items-center justify-between px-1 transition-all duration-500">
                            <div class="absolute left-1/2 bottom-2 -translate-x-1/2 z-30 flex flex-col items-center pointer-events-none">
                                <div id="scale-needle" class="w-2 h-20 bg-rose-500 rounded-full needle-transition shadow-lg relative" style="transform: rotate(0deg);">
                                    <div class="absolute -top-2 left-1/2 -translate-x-1/2 w-0 h-0 border-l-[7px] border-l-transparent border-r-[7px] border-r-transparent border-b-[14px] border-b-rose-500"></div>
                                </div>
                            </div>

                            <div class="absolute left-1/2 top-1/2 -translate-x-1/2 -translate-y-1/2 w-8 h-8 bg-slate-900 border-2 border-amber-400 rounded-full shadow-inner z-40 flex items-center justify-center">
                                <div class="w-3 h-3 bg-amber-400 rounded-full"></div>
                            </div>
                        </div>

                        <div class="w-full flex justify-between absolute bottom-5 left-0 right-0 px-2 pointer-events-none">
                            <div id="left-pan-assembly" class="pan-counter-rotate flex flex-col items-center pointer-events-auto w-48 sm:w-60">
                                <div id="left-drop-zone"
                                     ondragover="handleDragOver(event)"
                                     ondragleave="handleDragLeave(event)"
                                     ondrop="handleDrop(event, 'left')"
                                     class="w-full relative flex flex-col items-center justify-end min-h-[150px] transition-all">

                                    <div id="left-pan-items" class="w-full flex flex-wrap items-end justify-center gap-1.5 pb-2 z-10 min-h-[50px] max-h-[130px] overflow-y-auto"></div>

                                    <div class="w-full h-8 shelf-platform rounded-xl flex items-center justify-center relative shadow-lg border-2 z-20 transition-all duration-500">
                                        <span class="bg-black/60 text-white font-display text-[11px] px-3.5 py-0.5 rounded-full uppercase tracking-wider backdrop-blur-sm font-bold whitespace-nowrap">
                                            Półka Lewa
                                        </span>
                                    </div>

                                    <div class="w-4 h-4 pillar-stem rounded-b-md shadow-sm"></div>
                                </div>
                            </div>

                            <div id="right-pan-assembly" class="pan-counter-rotate flex flex-col items-center pointer-events-auto w-48 sm:w-60">
                                <div id="right-drop-zone"
                                     ondragover="handleDragOver(event)"
                                     ondragleave="handleDragLeave(event)"
                                     ondrop="handleDrop(event, 'right')"
                                     class="w-full relative flex flex-col items-center justify-end min-h-[150px] transition-all">

                                    <div id="right-pan-items" class="w-full flex flex-wrap items-end justify-center gap-1.5 pb-2 z-10 min-h-[50px] max-h-[130px] overflow-y-auto"></div>

                                    <div class="w-full h-8 shelf-platform rounded-xl flex items-center justify-center relative shadow-lg border-2 z-20 transition-all duration-500">
                                        <span class="bg-black/60 text-white font-display text-[11px] px-3.5 py-0.5 rounded-full uppercase tracking-wider backdrop-blur-sm font-bold whitespace-nowrap">
                                            Półka Prawa
                                        </span>
                                    </div>

                                    <div class="w-4 h-4 pillar-stem rounded-b-md shadow-sm"></div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>

                <div class="w-full flex flex-col sm:flex-row items-center justify-between gap-2 pt-4 border-t border-white/10 text-xs z-10">
                    <button onclick="clearPan('left')" class="w-full sm:w-auto px-4 py-2.5 rounded-xl bg-slate-500/10 hover:bg-rose-500/20 text-slate-700 dark:text-slate-200 hover:text-rose-400 font-bold flex items-center justify-center gap-1.5 transition border border-white/10">
                        🗑️ Wyczyść lewą szalkę
                    </button>

                    <button onclick="resetScale()" class="w-full sm:w-auto px-5 py-2.5 rounded-xl bg-rose-500/20 hover:bg-rose-500/30 text-rose-500 dark:text-rose-300 font-extrabold flex items-center justify-center gap-1.5 transition border border-rose-500/30 shadow-sm">
                        🔄 Wyczyść obie szalki
                    </button>

                    <button onclick="clearPan('right')" class="w-full sm:w-auto px-4 py-2.5 rounded-xl bg-slate-500/10 hover:bg-rose-500/20 text-slate-700 dark:text-slate-200 hover:text-rose-400 font-bold flex items-center justify-center gap-1.5 transition border border-white/10">
                        🗑️ Wyczyść prawą szalkę
                    </button>
                </div>
            </div>

            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div class="glass-card rounded-2xl p-4 shadow-sm border border-sky-400/20">
                    <div class="flex items-center justify-between mb-2">
                        <span class="font-display font-bold text-sky-400 text-sm flex items-center gap-1.5">
                            <span class="w-2.5 h-2.5 rounded-full bg-sky-400"></span> Szalka Lewa
                        </span>
                        <div class="flex items-center gap-1.5">
                            <span id="left-total-badge" class="text-xs font-bold text-sky-400 bg-sky-500/10 px-2.5 py-0.5 rounded-lg border border-sky-400/30">
                                0 g
                            </span>
                        </div>
                    </div>

                    <div class="grid grid-cols-2 sm:grid-cols-4 gap-1.5 text-xs">
                        <div class="bg-black/10 p-2 rounded-xl border border-white/10">
                            <div class="opacity-60 text-[10px] font-medium">Gramy (g)</div>
                            <div id="left-val-g" class="font-bold text-xs sm:text-sm mt-0.5">0 g</div>
                        </div>
                        <div class="bg-black/10 p-2 rounded-xl border border-white/10">
                            <div class="opacity-60 text-[10px] font-medium">Dekagramy (dag)</div>
                            <div id="left-val-dag" class="font-bold text-xs sm:text-sm mt-0.5">0 dag</div>
                        </div>
                        <div class="bg-black/10 p-2 rounded-xl border border-white/10">
                            <div class="opacity-60 text-[10px] font-medium">Kilogramy (kg)</div>
                            <div id="left-val-kg" class="font-bold text-xs sm:text-sm mt-0.5">0 kg</div>
                        </div>
                        <div class="bg-black/10 p-2 rounded-xl border border-white/10">
                            <div class="opacity-60 text-[10px] font-medium">Miligramy (mg)</div>
                            <div id="left-val-mg" class="font-bold text-xs sm:text-sm mt-0.5">0 mg</div>
                        </div>
                    </div>
                </div>

                <div class="glass-card rounded-2xl p-4 shadow-sm border border-indigo-400/20">
                    <div class="flex items-center justify-between mb-2">
                        <span class="font-display font-bold text-indigo-400 text-sm flex items-center gap-1.5">
                            <span class="w-2.5 h-2.5 rounded-full bg-indigo-400"></span> Szalka Prawa
                        </span>
                        <div class="flex items-center gap-1.5">
                            <span id="right-total-badge" class="text-xs font-bold text-indigo-400 bg-indigo-500/10 px-2.5 py-0.5 rounded-lg border border-indigo-400/30">
                                0 g
                            </span>
                        </div>
                    </div>

                    <div class="grid grid-cols-2 sm:grid-cols-4 gap-1.5 text-xs">
                        <div class="bg-black/10 p-2 rounded-xl border border-white/10">
                            <div class="opacity-60 text-[10px] font-medium">Gramy (g)</div>
                            <div id="right-val-g" class="font-bold text-xs sm:text-sm mt-0.5">0 g</div>
                        </div>
                        <div class="bg-black/10 p-2 rounded-xl border border-white/10">
                            <div class="opacity-60 text-[10px] font-medium">Dekagramy (dag)</div>
                            <div id="right-val-dag" class="font-bold text-xs sm:text-sm mt-0.5">0 dag</div>
                        </div>
                        <div class="bg-black/10 p-2 rounded-xl border border-white/10">
                            <div class="opacity-60 text-[10px] font-medium">Kilogramy (kg)</div>
                            <div id="right-val-kg" class="font-bold text-xs sm:text-sm mt-0.5">0 kg</div>
                        </div>
                        <div class="bg-black/10 p-2 rounded-xl border border-white/10">
                            <div class="opacity-60 text-[10px] font-medium">Miligramy (mg)</div>
                            <div id="right-val-mg" class="font-bold text-xs sm:text-sm mt-0.5">0 mg</div>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <section class="lg:col-span-5 flex flex-col gap-4">
            <div class="glass-card rounded-3xl p-4 sm:p-5 shadow-md flex-1 flex flex-col">
                <div class="flex items-center justify-between mb-3">
                    <h2 class="font-display font-bold text-lg flex items-center gap-2">
                        📦 Biblioteka Obiektów i Odważników
                    </h2>
                    <span class="text-[11px] opacity-60 font-medium">Przeciągnij lub kliknij</span>
                </div>

                <div class="flex border-b border-white/10 mb-4 gap-2 overflow-x-auto pb-1">
                    <button id="tab-weights_small" onclick="switchTab('weights_small')" class="pb-2 text-xs font-bold border-b-2 border-sky-400 text-sky-400 transition whitespace-nowrap">
                        Odważniki (1g - 50g)
                    </button>
                    <button id="tab-weights_large" onclick="switchTab('weights_large')" class="pb-2 text-xs font-semibold opacity-60 hover:opacity-100 transition whitespace-nowrap">
                        Odważniki (100g - 2kg)
                    </button>
                    <button id="tab-objects" onclick="switchTab('objects')" class="pb-2 text-xs font-semibold opacity-60 hover:opacity-100 transition whitespace-nowrap">
                        Przedmioty z życia
                    </button>
                </div>

                <div id="palette-items-container" class="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-2 xl:grid-cols-3 gap-2.5 overflow-y-auto max-h-[460px] pr-1"></div>

                <div class="mt-4 pt-4 border-t border-white/10">
                    <h3 class="font-display text-xs font-bold uppercase tracking-wider opacity-70 mb-2">💡 Przelicznik Metryczny</h3>
                    <div class="grid grid-cols-2 gap-2 text-[11px]">
                        <div class="bg-black/10 p-2 rounded-xl border border-white/10">
                            <span class="font-bold">1 dag</span> = 10 g
                        </div>
                        <div class="bg-black/10 p-2 rounded-xl border border-white/10">
                            <span class="font-bold">1 kg</span> = 100 dag (1 000 g)
                        </div>
                        <div class="bg-black/10 p-2 rounded-xl border border-white/10">
                            <span class="font-bold">1 g</span> = 1 000 mg
                        </div>
                        <div class="bg-black/10 p-2 rounded-xl border border-white/10">
                            <span class="font-bold">2 kg</span> = 200 dag (2 000 g)
                        </div>
                    </div>
                </div>
            </div>
        </section>
    </main>

    <footer class="max-w-7xl mx-auto w-full mt-6 text-center text-xs opacity-50 py-2">
        Nowa Interaktywna Waga Metryczna • Edukacyjny Symulator Fizyczny • System Metryczny
    </footer>

    <script>
        const ITEM_LIBRARY = [
            { id: 'm1', name: '1 g', category: 'weights_small', massGrams: 1, icon: '⚙️', color: 'bg-amber-100 text-amber-950 border-amber-300' },
            { id: 'm2', name: '2 g', category: 'weights_small', massGrams: 2, icon: '⚙️', color: 'bg-amber-200 text-amber-950 border-amber-400' },
            { id: 'm5', name: '5 g', category: 'weights_small', massGrams: 5, icon: '🪙', color: 'bg-amber-300 text-amber-950 border-amber-500' },
            { id: 'm10', name: '10 g', category: 'weights_small', massGrams: 10, icon: '🪙', sub: '1 dag', color: 'bg-yellow-200 text-yellow-950 border-yellow-400' },
            { id: 'm20', name: '20 g', category: 'weights_small', massGrams: 20, icon: '⚙️', sub: '2 dag', color: 'bg-emerald-200 text-emerald-950 border-emerald-400' },
            { id: 'm50', name: '50 g', category: 'weights_small', massGrams: 50, icon: '⚙️', sub: '5 dag', color: 'bg-sky-200 text-sky-950 border-sky-400' },

            { id: 'm100', name: '100 g', category: 'weights_large', massGrams: 100, icon: '🏋️', sub: '10 dag', color: 'bg-blue-200 text-blue-950 border-blue-400' },
            { id: 'm200', name: '200 g', category: 'weights_large', massGrams: 200, icon: '🏋️', sub: '20 dag', color: 'bg-indigo-200 text-indigo-950 border-indigo-400' },
            { id: 'm500', name: '500 g', category: 'weights_large', massGrams: 500, icon: '🧱', sub: '50 dag', color: 'bg-purple-200 text-purple-950 border-purple-400' },
            { id: 'm1000', name: '1 kg', category: 'weights_large', massGrams: 1000, icon: '⚖️', sub: '100 dag', color: 'bg-rose-200 text-rose-950 border-rose-400' },
            { id: 'm2000', name: '2 kg', category: 'weights_large', massGrams: 2000, icon: '🏋️‍♂️', sub: '200 dag', color: 'bg-red-300 text-red-950 border-red-500' },

            { id: 'o1', name: 'Piórko', category: 'objects', massGrams: 1, icon: '🪶', sub: '1 g', color: 'bg-slate-100 text-slate-800 border-slate-300' },
            { id: 'o2', name: 'Moneta 5 zł', category: 'objects', massGrams: 7, icon: '🪙', sub: '7 g', color: 'bg-yellow-100 text-yellow-900 border-yellow-300' },
            { id: 'o_straw', name: 'Truskawka', category: 'objects', massGrams: 20, icon: '🍓', sub: '2 dag (20 g)', color: 'bg-rose-100 text-rose-900 border-rose-300' },
            { id: 'o3', name: 'Jabłko', category: 'objects', massGrams: 150, icon: '🍎', sub: '15 dag (150 g)', color: 'bg-red-100 text-red-900 border-red-300' },
            { id: 'o4', name: 'Smartfon', category: 'objects', massGrams: 180, icon: '📱', sub: '18 dag (180 g)', color: 'bg-slate-200 text-slate-900 border-slate-400' },
            { id: 'o5', name: 'Woda 500ml', category: 'objects', massGrams: 500, icon: '🧴', sub: '50 dag (500 g)', color: 'bg-sky-100 text-sky-950 border-sky-400' },
            { id: 'o6', name: 'Książka', category: 'objects', massGrams: 800, icon: '📖', sub: '80 dag (800 g)', color: 'bg-amber-100 text-amber-950 border-amber-300' },
            { id: 'o7', name: 'Laptop', category: 'objects', massGrams: 1500, icon: '💻', sub: '1 kg 50 dag', color: 'bg-gray-200 text-gray-950 border-gray-400' },
            { id: 'o8', name: 'Kot', category: 'objects', massGrams: 4000, icon: '🐱', sub: '4 kg (400 dag)', color: 'bg-orange-100 text-orange-950 border-orange-300' },
        ];

        let activeTab = 'weights_small';
        let currentTheme = 'lab';
        let appMode = 'free';
        let soundEnabled = true;

        let leftPan = [];
        let rightPan = [];

        const QUIZ_CHALLENGES = [
            {
                title: "Ważenie Truskawki (20 g)",
                desc: "Truskawka na prawej szalce waży 20 g. Umieść odważnik 20 g na lewej szalce.",
                setup: () => {
                    leftPan = [];
                    rightPan = [{ instanceId: Date.now(), item: ITEM_LIBRARY.find(i => i.id === 'o_straw') }];
                },
                check: (l, r) => Math.abs(l - r) < 0.1
            },
            {
                title: "Ważenie Jabłka (150 g)",
                desc: "Jabłko na prawej szalce waży 150 g. Umieść odważniki 100 g oraz 50 g na lewej szalce, aby uzyskać równowagę.",
                setup: () => {
                    leftPan = [];
                    rightPan = [{ instanceId: Date.now(), item: ITEM_LIBRARY.find(i => i.id === 'o3') }];
                },
                check: (l, r) => Math.abs(l - r) < 0.1
            },
            {
                title: "Zrównoważ Monetę 5 zł (7 g)",
                desc: "Zrównoważ monetę 7 g używając odważników: 5 g + 2 g.",
                setup: () => {
                    leftPan = [];
                    rightPan = [{ instanceId: Date.now(), item: ITEM_LIBRARY.find(i => i.id === 'o2') }];
                },
                check: (l, r) => Math.abs(l - r) < 0.1
            },
            {
                title: "Ważenie Butelki Wody (500 g)",
                desc: "Zrównoważ butelkę wody 500 g używając odważnika 500 g lub kombinacji 200 g + 200 g + 100 g.",
                setup: () => {
                    leftPan = [];
                    rightPan = [{ instanceId: Date.now(), item: ITEM_LIBRARY.find(i => i.id === 'o5') }];
                },
                check: (l, r) => Math.abs(l - r) < 0.1
            },
            {
                title: "Ważenie Kota (4 kg)",
                desc: "Kot waży 4 kg (4 000 g). Użyj dwóch odważników 2 kg na lewej szalce.",
                setup: () => {
                    leftPan = [];
                    rightPan = [{ instanceId: Date.now(), item: ITEM_LIBRARY.find(i => i.id === 'o8') }];
                },
                check: (l, r) => Math.abs(l - r) < 0.1
            }
        ];
        let currentQuizIndex = 0;

        function setTheme(themeName) {
            currentTheme = themeName;
            document.body.className = `theme-${themeName} p-2 sm:p-4 lg:p-6 flex flex-col min-h-screen`;

            ['lab', 'brass', 'school'].forEach(t => {
                const btn = document.getElementById(`theme-btn-${t}`);
                if (t === themeName) {
                    btn.className = "px-3 py-1.5 rounded-xl transition flex items-center justify-center gap-1.5 bg-sky-500 text-white shadow font-bold opacity-100";
                } else {
                    btn.className = "px-3 py-1.5 rounded-xl transition flex items-center justify-center gap-1.5 opacity-70 hover:opacity-100";
                }
            });
        }

        let audioCtx = null;
        function getAudioContext() {
            if (!audioCtx) {
                audioCtx = new (window.AudioContext || window.webkitAudioContext)();
            }
            return audioCtx;
        }

        function playSound(type) {
            if (!soundEnabled) return;
            try {
                const ctx = getAudioContext();
                if (ctx.state === 'suspended') ctx.resume();

                const osc = ctx.createOscillator();
                const gain = ctx.createGain();
                osc.connect(gain);
                gain.connect(ctx.destination);

                if (type === 'add') {
                    osc.type = 'sine';
                    osc.frequency.setValueAtTime(360, ctx.currentTime);
                    osc.frequency.exponentialRampToValueAtTime(580, ctx.currentTime + 0.08);
                    gain.gain.setValueAtTime(0.15, ctx.currentTime);
                    gain.gain.exponentialRampToValueAtTime(0.01, ctx.currentTime + 0.08);
                    osc.start();
                    osc.stop(ctx.currentTime + 0.08);
                } else if (type === 'remove') {
                    osc.type = 'sine';
                    osc.frequency.setValueAtTime(500, ctx.currentTime);
                    osc.frequency.exponentialRampToValueAtTime(240, ctx.currentTime + 0.08);
                    gain.gain.setValueAtTime(0.12, ctx.currentTime);
                    gain.gain.exponentialRampToValueAtTime(0.01, ctx.currentTime + 0.08);
                    osc.start();
                    osc.stop(ctx.currentTime + 0.08);
                } else if (type === 'balance') {
                    const now = ctx.currentTime;
                    [523.25, 659.25, 783.99, 1046.50].forEach((freq, idx) => {
                        const o = ctx.createOscillator();
                        const g = ctx.createGain();
                        o.type = 'triangle';
                        o.frequency.setValueAtTime(freq, now + idx * 0.07);
                        g.gain.setValueAtTime(0.1, now + idx * 0.07);
                        g.gain.exponentialRampToValueAtTime(0.001, now + idx * 0.07 + 0.3);
                        o.connect(g);
                        g.connect(ctx.destination);
                        o.start(now + idx * 0.07);
                        o.stop(now + idx * 0.07 + 0.3);
                    });
                }
            } catch(e) {}
        }

        function toggleSound() {
            soundEnabled = !soundEnabled;
            document.getElementById('btn-sound').innerText = soundEnabled ? '🔊' : '🔇';
        }

        function getTotalMassGrams(panItems) {
            return panItems.reduce((sum, entry) => sum + entry.item.massGrams, 0);
        }

        function updateScaleUI() {
            const leftGrams = getTotalMassGrams(leftPan);
            const rightGrams = getTotalMassGrams(rightPan);
            const diffGrams = rightGrams - leftGrams;

            renderPanItems('left', leftPan);
            renderPanItems('right', rightPan);

            const maxTiltAngle = 16;
            const sensitivity = 400;
            let angle = (diffGrams / sensitivity) * maxTiltAngle;
            angle = Math.max(-maxTiltAngle, Math.min(maxTiltAngle, angle));

            const beamEl = document.getElementById('scale-beam');
            const needleEl = document.getElementById('scale-needle');
            beamEl.style.transform = `rotate(${angle}deg)`;
            needleEl.style.transform = `rotate(${angle}deg)`;

            document.getElementById('left-pan-assembly').style.transform = `rotate(${-angle}deg)`;
            document.getElementById('right-pan-assembly').style.transform = `rotate(${-angle}deg)`;

            const statusDot = document.getElementById('status-dot');
            const statusText = document.getElementById('scale-status-text');
            const massDiffVal = document.getElementById('mass-diff-val');

            const absDiff = Math.abs(diffGrams);
            massDiffVal.innerText = formatMassGrams(absDiff);

            if (absDiff < 0.1) {
                statusDot.className = "w-3 h-3 rounded-full bg-emerald-400 animate-pulse";
                statusText.innerText = "Idealna Równowaga!";

                if (leftGrams > 0 || rightGrams > 0) {
                    playSound('balance');
                    if (appMode === 'quiz') checkQuizCompletion();
                }
            } else if (diffGrams < 0) {
                statusDot.className = "w-3 h-3 rounded-full bg-sky-400";
                statusText.innerText = "Przechylenie w lewo ⬅️";
            } else {
                statusDot.className = "w-3 h-3 rounded-full bg-indigo-400";
                statusText.innerText = "Przechylenie w prawo ➡️";
            }

            updateUnitCard('left', leftGrams);
            updateUnitCard('right', rightGrams);
        }

        function formatMassGrams(g) {
            g = Math.round(g);
            if (g >= 1000) {
                const kg = Math.floor(g / 1000);
                const remG = g % 1000;
                if (remG === 0) return kg + " kg";
                return kg + " kg " + remG + " g";
            }
            return g + " g";
        }

        function updateUnitCard(side, massGrams) {
            document.getElementById(`${side}-total-badge`).innerText = formatMassGrams(massGrams);

            const g = Math.round(massGrams);
            const dag = Math.floor(g / 10);
            const remGFromDag = g % 10;
            const kg = Math.floor(g / 1000);
            const remG = g % 1000;
            const mg = g * 1000;

            document.getElementById(`${side}-val-g`).innerText = g.toLocaleString('pl-PL') + ' g';
            document.getElementById(`${side}-val-dag`).innerText = dag > 0 ? (remGFromDag > 0 ? `${dag} dag ${remGFromDag} g` : `${dag} dag`) : '0 dag';
            document.getElementById(`${side}-val-kg`).innerText = kg > 0 ? (remG > 0 ? `${kg} kg ${remG} g` : `${kg} kg`) : '0 kg';
            document.getElementById(`${side}-val-mg`).innerText = mg.toLocaleString('pl-PL') + ' mg';
        }

        function renderPanItems(side, items) {
            const container = document.getElementById(`${side}-pan-items`);
            container.innerHTML = '';

            items.forEach((entry) => {
                const el = document.createElement('div');
                el.className = `animate-pop px-2.5 py-1 rounded-xl text-xs font-bold border flex items-center gap-1.5 shadow-md cursor-pointer hover:scale-105 transition whitespace-nowrap shrink-0 leading-none ${entry.item.color}`;
                el.title = "Kliknij, aby usunąć ten przedmiot z szalki";
                el.innerHTML = `
                    <span class="text-sm">${entry.item.icon}</span>
                    <span class="whitespace-nowrap font-bold">${entry.item.name}</span>
                    <span class="text-[10px] opacity-75 font-black ml-0.5">✕</span>
                `;
                el.onclick = () => removeItemFromPan(side, entry.instanceId);
                container.appendChild(el);
            });
        }

        const MAX_PAN_ITEMS = 10;

        function showToast(message) {
            const toast = document.getElementById('toast-notification');
            if (!toast) return;
            toast.innerText = message;
            toast.classList.remove('opacity-0', 'pointer-events-none');
            toast.classList.add('opacity-100');
            setTimeout(() => {
                toast.classList.remove('opacity-100');
                toast.classList.add('opacity-0', 'pointer-events-none');
            }, 2200);
        }

        function addItemToPan(side, itemId) {
            const targetPan = side === 'left' ? leftPan : rightPan;
            if (targetPan.length >= MAX_PAN_ITEMS) {
                showToast(`⚠️ Maksymalny limit to ${MAX_PAN_ITEMS} obiektów na szalce!`);
                return;
            }

            const item = ITEM_LIBRARY.find(i => i.id === itemId);
            if (!item) return;

            const instance = {
                instanceId: Date.now() + Math.random(),
                item: item
            };

            if (side === 'left') leftPan.push(instance);
            else rightPan.push(instance);

            playSound('add');
            updateScaleUI();
        }

        function removeItemFromPan(side, instanceId) {
            if (side === 'left') {
                leftPan = leftPan.filter(i => i.instanceId !== instanceId);
            } else {
                rightPan = rightPan.filter(i => i.instanceId !== instanceId);
            }
            playSound('remove');
            updateScaleUI();
        }

        function clearPan(side) {
            if (side === 'left') leftPan = [];
            else rightPan = [];
            playSound('remove');
            updateScaleUI();
        }

        function resetScale() {
            leftPan = [];
            rightPan = [];
            playSound('remove');
            updateScaleUI();
        }

        function switchTab(tabCategory) {
            activeTab = tabCategory;
            ['weights_small', 'weights_large', 'objects'].forEach(t => {
                const btn = document.getElementById(`tab-${t}`);
                if (btn) {
                    if (t === tabCategory) {
                        btn.className = "pb-2 text-xs font-bold border-b-2 border-sky-400 text-sky-400 transition whitespace-nowrap opacity-100";
                    } else {
                        btn.className = "pb-2 text-xs font-semibold opacity-60 hover:opacity-100 transition whitespace-nowrap";
                    }
                }
            });
            renderPalette();
        }

        function renderPalette() {
            const container = document.getElementById('palette-items-container');
            container.innerHTML = '';

            const filteredItems = ITEM_LIBRARY.filter(item => item.category === activeTab);

            filteredItems.forEach(item => {
                const card = document.createElement('div');
                card.className = `palette-card p-2.5 rounded-2xl border flex flex-col justify-between items-center text-center cursor-grab active:cursor-grabbing hover:shadow-md transition bg-black/10 border-white/10`;
                card.draggable = true;

                card.ondragstart = (e) => {
                    e.dataTransfer.setData('text/plain', item.id);
                };

                card.innerHTML = `
                    <div class="text-2xl mb-1">${item.icon}</div>
                    <div class="font-display font-bold text-xs whitespace-nowrap leading-tight">${item.name}</div>
                    ${item.sub ? `<div class="text-[10px] opacity-75 font-medium whitespace-nowrap mt-0.5">${item.sub}</div>` : ''}

                    <div class="flex items-center gap-1 w-full mt-2 pt-2 border-t border-white/10">
                        <button onclick="addItemToPan('left', '${item.id}')" class="btn-add-left flex-1 py-1 rounded-lg bg-sky-500/20 hover:bg-sky-500/30 text-sky-300 font-bold text-[10px] border border-sky-500/30 transition whitespace-nowrap" title="Dodaj na lewą szalkę">
                            + Lewa
                        </button>
                        <button onclick="addItemToPan('right', '${item.id}')" class="btn-add-right flex-1 py-1 rounded-lg bg-indigo-500/20 hover:bg-indigo-500/30 text-indigo-300 font-bold text-[10px] border border-indigo-500/30 transition whitespace-nowrap" title="Dodaj na prawą szalkę">
                            + Prawa
                        </button>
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
            const itemId = e.dataTransfer.getData('text/plain');
            if (itemId) {
                addItemToPan(side, itemId);
            }
        }

        function setAppMode(mode) {
            appMode = mode;
            const btnFree = document.getElementById('btn-mode-free');
            const btnQuiz = document.getElementById('btn-mode-quiz');
            const quizBanner = document.getElementById('quiz-banner');

            if (mode === 'free') {
                btnFree.className = "px-3.5 py-1.5 rounded-xl transition-all duration-200 bg-white text-slate-900 font-bold shadow-sm";
                btnQuiz.className = "px-3.5 py-1.5 rounded-xl transition-all duration-200 opacity-70 hover:opacity-100";
                quizBanner.classList.add('hidden');
            } else {
                btnQuiz.className = "px-3.5 py-1.5 rounded-xl transition-all duration-200 bg-amber-500 text-white font-bold shadow-sm";
                btnFree.className = "px-3.5 py-1.5 rounded-xl transition-all duration-200 opacity-70 hover:opacity-100";
                quizBanner.classList.remove('hidden');
                loadQuizChallenge(currentQuizIndex);
            }
        }

        function loadQuizChallenge(index) {
            const challenge = QUIZ_CHALLENGES[index % QUIZ_CHALLENGES.length];
            document.getElementById('quiz-title').innerText = challenge.title;
            document.getElementById('quiz-desc').innerText = challenge.desc;
            challenge.setup();
            updateScaleUI();
        }

        function nextChallenge() {
            currentQuizIndex = (currentQuizIndex + 1) % QUIZ_CHALLENGES.length;
            loadQuizChallenge(currentQuizIndex);
        }

        function checkQuizCompletion() {
            const leftG = getTotalMassGrams(leftPan);
            const rightG = getTotalMassGrams(rightPan);
            const challenge = QUIZ_CHALLENGES[currentQuizIndex % QUIZ_CHALLENGES.length];

            if (challenge.check(leftG, rightG)) {
                try {
                    confetti({
                        particleCount: 80,
                        spread: 70,
                        origin: { y: 0.6 }
                    });
                } catch(e) {}
            }
        }

        window.onload = function() {
            renderPalette();
            updateScaleUI();
        };
    </script>
</body>
</html>
"""


def pokaz_symulator() -> None:
    st.markdown(
        """
        <style>
            .block-container {
                max-width: 1380px !important;
                padding-top: 1rem !important;
                padding-bottom: 1.5rem !important;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )
    components.html(_WAGA_HTML, height=1060, scrolling=True)
