# -*- coding: utf-8 -*-
"""
19-25 ARALIK ARASI MÜFİT HOCA ÖDEVLER
Deneme Sınavı Dizgi Kalitesinde PDF Üretici (Chrome + Playwright + Yerel KaTeX Vektör Dizgi + SVG Şekiller)
- Günlük 15 soru × 7 gün (19–25 Aralık 2026) = 105 özgün çoktan seçmeli soru
- Her test tam 3 sayfa A4, 2 sütunlu gerçek deneme sınavı düzeni
- Her sorunun altında öğrencinin rahatça işlem yapması için geniş 'Çözüm / İşlem:' alanı
- PDF sonlarında cevap anahtarı yer almaz (günlük saat 18:00'de e-posta olarak gönderilir).
"""

import html
import os
import re
from pathlib import Path
from playwright.sync_api import sync_playwright

from questions_aralik_19_25_data import QUESTIONS_ARALIK_19_25, TEST_INFO

BASE_DIR = Path(__file__).resolve().parent
KATEX_DIR = BASE_DIR / "extracted_pages_analysis" / "katex"
TMP_HTML_DIR = BASE_DIR / "extracted_pages_analysis" / "html_aralik_19_25"
TMP_HTML_DIR.mkdir(parents=True, exist_ok=True)

CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
MAIN_TITLE = "19-25 ARALIK ARASI MÜFİT HOCA ÖDEVLER"


def svg_hinge(k_val: int, foot_val: int, height_val: int) -> str:
    return f"""
    <svg viewBox="0 0 280 96" class="q-svg" style="height:82px;">
      <rect x="6" y="4" width="268" height="88" rx="6" fill="#FFFBEB" stroke="#D97706" stroke-width="1"/>
      <!-- Number line -->
      <line x1="22" y1="74" x2="258" y2="74" stroke="#1E293B" stroke-width="1.6"/>
      <polygon points="18,74 26,70.5 26,77.5" fill="#1E293B"/>
      <polygon points="262,74 254,70.5 254,77.5" fill="#1E293B"/>
      <!-- Ticks -->
      <line x1="126" y1="70" x2="126" y2="78" stroke="#1E293B" stroke-width="1.4"/>
      <line x1="178" y1="70" x2="178" y2="78" stroke="#1E293B" stroke-width="1.4"/>
      <text x="126" y="88" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0F172A">{k_val}</text>
      <text x="178" y="88" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0F172A">{foot_val}</text>
      <!-- Vertical altitude -->
      <line x1="178" y1="22" x2="178" y2="74" stroke="#64748B" stroke-width="1.1" stroke-dasharray="3,2.5"/>
      <!-- Right angle symbol -->
      <polyline points="170,74 170,66 178,66" fill="none" stroke="#475569" stroke-width="1"/>
      <circle cx="174" cy="70" r="1.1" fill="#475569"/>
      <text x="184" y="51" font-size="10" font-weight="700" fill="#334155">{height_val} br</text>
      <!-- Hinged segment KL -->
      <line x1="126" y1="74" x2="178" y2="26" stroke="#DB2777" stroke-width="2.4" stroke-linecap="round"/>
      <circle cx="126" cy="74" r="3" fill="#1E293B"/>
      <circle cx="178" cy="26" r="3" fill="#DB2777"/>
      <text x="118" y="69" text-anchor="end" font-size="10.5" font-weight="700" fill="#1E3A8A">K</text>
      <text x="197" y="29" font-size="10.5" font-weight="700" fill="#BE185D">L</text>
      <!-- Rotation arrows cleanly above L -->
      <path d="M 162 19 Q 178 10 194 19" fill="none" stroke="#1E293B" stroke-width="1.15"/>
      <polygon points="159,21 165,16.5 165,21.5" fill="#1E293B"/>
      <polygon points="197,21 191,21.5 191,16.5" fill="#1E293B"/>
    </svg>
    """


def svg_arsa_three(area_label: str, sub_note: str = "① = 42 m²", equal_bottom: bool = False) -> str:
    sq_x = 58
    sq_w = 92
    if equal_bottom:
        split_y = 49
        split_x = sq_x + 46
        ticks = f"""
          <line x1="{sq_x + 23}" y1="89" x2="{sq_x + 23}" y2="95" stroke="#1E293B" stroke-width="1.2"/>
          <line x1="{sq_x + 69}" y1="89" x2="{sq_x + 69}" y2="95" stroke="#1E293B" stroke-width="1.2"/>
          <line x1="{sq_x - 3}" y1="70" x2="{sq_x + 3}" y2="70" stroke="#1E293B" stroke-width="1.2"/>
          <line x1="{sq_x + sq_w - 3}" y1="70" x2="{sq_x + sq_w + 3}" y2="70" stroke="#1E293B" stroke-width="1.2"/>
        """
    else:
        split_y = 33
        split_x = sq_x + 30
        ticks = ""
    return f"""
    <svg viewBox="0 0 280 98" class="q-svg" style="height:84px;">
      <!-- Main square -->
      <rect x="{sq_x}" y="6" width="{sq_w}" height="{split_y - 6}" fill="#A7F3D0" stroke="#0F172A" stroke-width="1.3"/>
      <rect x="{sq_x}" y="{split_y}" width="{split_x - sq_x}" height="{92 - split_y}" fill="#FED7AA" stroke="#0F172A" stroke-width="1.3"/>
      <rect x="{split_x}" y="{split_y}" width="{sq_x + sq_w - split_x}" height="{92 - split_y}" fill="#BAE6FD" stroke="#0F172A" stroke-width="1.3"/>
      {ticks}
      <!-- Badges -->
      <circle cx="{sq_x + sq_w/2:.1f}" cy="{(6 + split_y)/2:.1f}" r="8" fill="#FFFFFF" stroke="#065F46" stroke-width="1.1"/>
      <text x="{sq_x + sq_w/2:.1f}" y="{(6 + split_y)/2 + 3.5:.1f}" text-anchor="middle" font-size="9.5" font-weight="700" fill="#065F46">1</text>

      <circle cx="{(sq_x + split_x)/2:.1f}" cy="{(split_y + 92)/2:.1f}" r="8" fill="#FFFFFF" stroke="#9A3412" stroke-width="1.1"/>
      <text x="{(sq_x + split_x)/2:.1f}" y="{(split_y + 92)/2 + 3.5:.1f}" text-anchor="middle" font-size="9.5" font-weight="700" fill="#9A3412">3</text>

      <circle cx="{(split_x + sq_x + sq_w)/2:.1f}" cy="{(split_y + 92)/2:.1f}" r="8" fill="#FFFFFF" stroke="#075985" stroke-width="1.1"/>
      <text x="{(split_x + sq_x + sq_w)/2:.1f}" y="{(split_y + 92)/2 + 3.5:.1f}" text-anchor="middle" font-size="9.5" font-weight="700" fill="#075985">2</text>

      <!-- Side caption cleanly inside viewBox -->
      <text x="{sq_x + sq_w + 14}" y="44" font-size="9.2" font-weight="700" fill="#1E3A8A">Toplam Alan: {area_label}</text>
      <text x="{sq_x + sq_w + 14}" y="59" font-size="8.4" fill="#475569">{sub_note}</text>
    </svg>
    """


def svg_rect_add_tiles(h_lbl: str, blue_w: str, strip_w: str) -> str:
    return f"""
    <svg viewBox="0 0 296 92" class="q-svg" style="height:82px;">
      <!-- Şekil 1 (left) -->
      <text x="58" y="88" text-anchor="middle" font-size="8.5" font-style="italic" fill="#475569">Şekil 1</text>
      <rect x="14" y="24" width="16" height="50" fill="#FDBA74" stroke="#9A3412" stroke-width="1.1"/>
      <text x="22" y="18" text-anchor="middle" font-size="8.5" font-weight="700" fill="#9A3412">{strip_w}</text>
      <rect x="44" y="24" width="46" height="50" fill="#BAE6FD" stroke="#0369A1" stroke-width="1.1"/>
      <text x="67" y="18" text-anchor="middle" font-size="8.5" font-weight="700" fill="#0369A1">{blue_w}</text>
      <line x1="96" y1="24" x2="96" y2="74" stroke="#334155" stroke-width="0.9"/>
      <text x="100" y="52" font-size="8" font-weight="700" fill="#1E293B">{h_lbl}</text>

      <!-- Divider -->
      <line x1="142" y1="10" x2="142" y2="84" stroke="#CBD5E1" stroke-width="1" stroke-dasharray="3,2"/>

      <!-- Şekil 2 (right) -->
      <text x="219" y="88" text-anchor="middle" font-size="8.5" font-style="italic" fill="#475569">Şekil 2 (m adet eklenmiş)</text>
      <rect x="154" y="24" width="46" height="50" fill="#BAE6FD" stroke="#0369A1" stroke-width="1.1"/>
      <rect x="200" y="24" width="16" height="50" fill="#FDBA74" stroke="#9A3412" stroke-width="1.1"/>
      <rect x="216" y="24" width="16" height="50" fill="#FDBA74" stroke="#9A3412" stroke-width="1.1"/>
      <rect x="232" y="24" width="28" height="50" fill="#FFF7ED" stroke="#9A3412" stroke-width="1" stroke-dasharray="2.5,2"/>
      <text x="246" y="52" text-anchor="middle" font-size="11" font-weight="700" fill="#9A3412">…</text>
      <rect x="260" y="24" width="16" height="50" fill="#FDBA74" stroke="#9A3412" stroke-width="1.1"/>
      <text x="177" y="18" text-anchor="middle" font-size="8.2" font-weight="700" fill="#0369A1">{blue_w}</text>
      <text x="238" y="18" text-anchor="middle" font-size="8.2" font-weight="700" fill="#9A3412">m tane ({strip_w})</text>
    </svg>
    """


def svg_two_rulers(
    top_divs: int,
    top_mark_idx: int,
    top_mark_lbl: str,
    top_unit: str,
    top_fill: str,
    top_stroke: str,
    bot_divs: int,
    bot_mark_idx: int,
    bot_mark_lbl: str,
    bot_unit: str,
    bot_fill: str,
    bot_stroke: str,
    obj_divs_on_top: int,
    obj_label: str,
) -> str:
    x0, rw = 20, 220
    t_step = rw / top_divs
    b_step = rw / bot_divs
    t_ticks = "".join(
        f'<line x1="{x0 + i*t_step:.1f}" y1="24" x2="{x0 + i*t_step:.1f}" y2="31" stroke="{top_stroke}" stroke-width="1.1"/>'
        for i in range(top_divs + 1)
    )
    b_ticks = "".join(
        f'<line x1="{x0 + i*b_step:.1f}" y1="73" x2="{x0 + i*b_step:.1f}" y2="80" stroke="{bot_stroke}" stroke-width="1.1"/>'
        for i in range(bot_divs + 1)
    )
    obj_w = obj_divs_on_top * t_step
    return f"""
    <svg viewBox="0 0 284 94" class="q-svg" style="height:86px;">
      <!-- Top ruler -->
      <rect x="{x0}" y="11" width="{rw}" height="20" rx="3" fill="{top_fill}" stroke="{top_stroke}" stroke-width="1.2"/>
      {t_ticks}
      <text x="{x0 + 3}" y="22" font-size="8.5" font-weight="700" fill="{top_stroke}">0</text>
      <text x="{x0 + top_mark_idx*t_step:.1f}" y="22" text-anchor="middle" font-size="8.5" font-weight="700" fill="{top_stroke}">{top_mark_lbl}</text>
      <text x="{x0 + rw + 6}" y="24" font-size="8.5" font-weight="700" fill="{top_stroke}">({top_unit})</text>

      <!-- Measured pencil/ribbon aligned under top ruler -->
      <rect x="{x0}" y="38" width="{obj_w - 8:.1f}" height="10" rx="2" fill="#10B981" stroke="#065F46" stroke-width="1"/>
      <polygon points="{x0 + obj_w - 8:.1f},38 {x0 + obj_w:.1f},43 {x0 + obj_w - 8:.1f},48" fill="#FDE68A" stroke="#065F46" stroke-width="0.9"/>
      <line x1="{x0 + obj_w:.1f}" y1="31" x2="{x0 + obj_w:.1f}" y2="49" stroke="#065F46" stroke-width="0.9" stroke-dasharray="2,2"/>
      <text x="{x0 + obj_w/2:.1f}" y="46" text-anchor="middle" font-size="7.6" font-weight="700" fill="#FFFFFF">{obj_label}</text>

      <!-- Bottom ruler -->
      <rect x="{x0}" y="60" width="{rw}" height="20" rx="3" fill="{bot_fill}" stroke="{bot_stroke}" stroke-width="1.2"/>
      {b_ticks}
      <text x="{x0 + 3}" y="71" font-size="8.5" font-weight="700" fill="{bot_stroke}">0</text>
      <text x="{x0 + bot_mark_idx*b_step:.1f}" y="71" text-anchor="middle" font-size="8.5" font-weight="700" fill="{bot_stroke}">{bot_mark_lbl}</text>
      <text x="{x0 + rw + 6}" y="73" font-size="8.5" font-weight="700" fill="{bot_stroke}">({bot_unit})</text>
    </svg>
    """


def svg_rod_measure_rulers() -> str:
    # Q60: Orange 4 parts (0, √32 at 2), Blue 8 parts (0, √72 at 4), plus chained blue rulers measuring √338 kema rod
    x0, rw = 16, 120
    o_ticks = "".join(f'<line x1="{x0 + i*30}" y1="18" x2="{x0 + i*30}" y2="24" stroke="#9A3412" stroke-width="1"/>' for i in range(5))
    b1_ticks = "".join(f'<line x1="{x0 + i*15}" y1="45" x2="{x0 + i*15}" y2="51" stroke="#075985" stroke-width="0.9"/>' for i in range(9))
    # Chained two blue rulers at bottom
    c_ticks1 = "".join(f'<line x1="{x0 + i*15}" y1="81" x2="{x0 + i*15}" y2="87" stroke="#075985" stroke-width="0.9"/>' for i in range(9))
    c_ticks2 = "".join(f'<line x1="{x0 + 120 + i*15}" y1="81" x2="{x0 + 120 + i*15}" y2="87" stroke="#075985" stroke-width="0.9"/>' for i in range(9))
    return f"""
    <svg viewBox="0 0 286 96" class="q-svg" style="height:86px;">
      <!-- Orange ruler -->
      <rect x="{x0}" y="8" width="{rw}" height="16" rx="2" fill="#FFEDD5" stroke="#9A3412" stroke-width="1.1"/>
      {o_ticks}
      <text x="{x0 + 2}" y="17" font-size="7.8" font-weight="700" fill="#9A3412">0</text>
      <text x="{x0 + 60}" y="17" text-anchor="middle" font-size="7.8" font-weight="700" fill="#9A3412">√32</text>
      <text x="{x0 + rw + 6}" y="19" font-size="8.2" font-weight="700" fill="#9A3412">Turuncu (4 bölme, kema)</text>

      <!-- Blue ruler -->
      <rect x="{x0}" y="35" width="{rw}" height="16" rx="2" fill="#E0F2FE" stroke="#075985" stroke-width="1.1"/>
      {b1_ticks}
      <text x="{x0 + 2}" y="44" font-size="7.8" font-weight="700" fill="#075985">0</text>
      <text x="{x0 + 60}" y="44" text-anchor="middle" font-size="7.8" font-weight="700" fill="#075985">√72</text>
      <text x="{x0 + rw + 6}" y="46" font-size="8.2" font-weight="700" fill="#075985">Mavi (8 bölme, tera)</text>

      <!-- Rod above two chained blue rulers -->
      <rect x="{x0}" y="59" width="120" height="8" rx="1.5" fill="#22C55E" stroke="#166534" stroke-width="0.9"/>
      <rect x="{x0 + 120}" y="59" width="75" height="8" rx="1.5" fill="#EF4444" stroke="#991B1B" stroke-width="0.9"/>
      <text x="{x0 + 96}" y="66" text-anchor="middle" font-size="7.2" font-weight="700" fill="#FFFFFF">√338 kema çubuk</text>
      <text x="{x0 + 202}" y="66" font-size="9" font-weight="700" fill="#DC2626">?</text>

      <!-- Two chained blue rulers -->
      <rect x="{x0}" y="71" width="120" height="16" rx="2" fill="#E0F2FE" stroke="#075985" stroke-width="1.1"/>
      {c_ticks1}
      <rect x="{x0 + 120}" y="71" width="120" height="16" rx="2" fill="#E0F2FE" stroke="#075985" stroke-width="1.1"/>
      {c_ticks2}
      <text x="{x0 + 60}" y="80" text-anchor="middle" font-size="7.4" font-weight="700" fill="#075985">1. Mavi Cetvel</text>
      <text x="{x0 + 180}" y="80" text-anchor="middle" font-size="7.4" font-weight="700" fill="#075985">2. Mavi Cetvel</text>
    </svg>
    """


def svg_stairs_height() -> str:
    return """
    <svg viewBox="0 0 280 96" class="q-svg" style="height:84px;">
      <rect x="16" y="4" width="248" height="88" rx="5" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>
      <!-- 4 steps descending left to right: step4 (top-left) down to step1 (right) -->
      <!-- Step 4 (h=56), Step 3 (h=42), Step 2 (h=28), Step 1 (h=14) from y=86 -->
      <polygon points="48,86 48,30 84,30 84,44 120,44 120,58 156,58 156,72 192,72 192,86" fill="#E2E8F0" stroke="#475569" stroke-width="1.2"/>
      <!-- Step labels -->
      <text x="66" y="41" text-anchor="middle" font-size="7.5" fill="#64748B">4.</text>
      <text x="102" y="55" text-anchor="middle" font-size="7.5" fill="#64748B">3.</text>
      <text x="138" y="69" text-anchor="middle" font-size="7.5" fill="#64748B">2.</text>
      <text x="174" y="82" text-anchor="middle" font-size="7.5" fill="#64748B">1.</text>

      <!-- Total height bracket on left -->
      <line x1="36" y1="30" x2="36" y2="86" stroke="#1E3A8A" stroke-width="1.1"/>
      <line x1="32" y1="30" x2="40" y2="30" stroke="#1E3A8A" stroke-width="1.1"/>
      <line x1="32" y1="86" x2="40" y2="86" stroke="#1E3A8A" stroke-width="1.1"/>
      <text x="20" y="61" font-size="8.5" font-weight="700" fill="#1E3A8A" transform="rotate(-90 27 61)">√128 br</text>

      <!-- Deniz on Step 3 (feet at y=44, head at y=16 -> height=28) -->
      <circle cx="102" cy="21" r="4.5" fill="#2563EB"/>
      <rect x="97.5" y="26" width="9" height="12" rx="2" fill="#2563EB"/>
      <line x1="100" y1="38" x2="100" y2="44" stroke="#2563EB" stroke-width="2"/>
      <line x1="104" y1="38" x2="104" y2="44" stroke="#2563EB" stroke-width="2"/>
      <text x="102" y="13" text-anchor="middle" font-size="8.5" font-weight="700" fill="#1D4ED8">Deniz</text>

      <!-- Ece on Step 1 (feet at y=72, head at y=16 -> height=56) -->
      <circle cx="174" cy="21" r="4.5" fill="#059669"/>
      <rect x="169" y="26" width="10" height="26" rx="2" fill="#059669"/>
      <line x1="171.5" y1="52" x2="171.5" y2="72" stroke="#059669" stroke-width="2.2"/>
      <line x1="176.5" y1="52" x2="176.5" y2="72" stroke="#059669" stroke-width="2.2"/>
      <text x="174" y="13" text-anchor="middle" font-size="8.5" font-weight="700" fill="#047857">Ece</text>

      <!-- Equal head-level dashed line -->
      <line x1="86" y1="16.5" x2="206" y2="16.5" stroke="#DC2626" stroke-width="1.1" stroke-dasharray="3,2"/>
      <text x="234" y="20" text-anchor="middle" font-size="7.5" font-weight="700" fill="#DC2626">Aynı Hiza</text>
    </svg>
    """


def svg_venn_number_sets() -> str:
    return """
    <svg viewBox="0 0 280 94" class="q-svg" style="height:84px;">
      <defs>
        <pattern id="hatchQ" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
          <line x1="0" y1="0" x2="0" y2="6" stroke="#3B82F6" stroke-width="1.6" opacity="0.55"/>
        </pattern>
      </defs>
      <!-- R box -->
      <rect x="14" y="6" width="252" height="82" rx="8" fill="#F8FAFC" stroke="#1E293B" stroke-width="1.4"/>
      <text x="256" y="20" text-anchor="end" font-size="11" font-weight="800" fill="#0F172A">ℝ</text>
      <!-- Q' region on right -->
      <rect x="196" y="24" width="58" height="54" rx="8" fill="#FEF3C7" stroke="#B45309" stroke-width="1.2"/>
      <text x="225" y="55" text-anchor="middle" font-size="11.5" font-weight="800" fill="#92400E">ℚ'</text>
      <!-- Q oval (hatched!) -->
      <rect x="24" y="14" width="162" height="66" rx="14" fill="url(#hatchQ)" stroke="#1D4ED8" stroke-width="1.4"/>
      <text x="172" y="29" text-anchor="end" font-size="11" font-weight="800" fill="#1D4ED8">ℚ</text>
      <!-- Z oval (solid white covering hatch) -->
      <rect x="34" y="24" width="114" height="48" rx="11" fill="#FFFFFF" stroke="#0F766E" stroke-width="1.3"/>
      <text x="137" y="40" text-anchor="end" font-size="10.5" font-weight="800" fill="#0F766E">ℤ</text>
      <!-- N oval -->
      <rect x="44" y="34" width="66" height="30" rx="8" fill="#ECFDF5" stroke="#047857" stroke-width="1.2"/>
      <text x="77" y="53" text-anchor="middle" font-size="10.5" font-weight="800" fill="#047857">ℕ</text>
    </svg>
    """


def svg_seesaw_root() -> str:
    return """
    <svg viewBox="0 0 280 92" class="q-svg" style="height:82px;">
      <!-- Ground -->
      <line x1="16" y1="82" x2="264" y2="82" stroke="#334155" stroke-width="1.4"/>
      <!-- Center fulcrum -->
      <polygon points="140,48 128,82 152,82" fill="#475569"/>
      <!-- Tilted plank (left high y=28, right low y=68) -->
      <line x1="56" y1="28" x2="224" y2="68" stroke="#1D4ED8" stroke-width="4.5" stroke-linecap="round"/>
      <!-- Ali (left) -->
      <circle cx="62" cy="14" r="5" fill="#1E3A8A"/>
      <line x1="62" y1="19" x2="62" y2="28" stroke="#1E3A8A" stroke-width="3"/>
      <text x="62" y="7" text-anchor="middle" font-size="8.5" font-weight="700" fill="#1E3A8A">Ali</text>
      <!-- Mert (right) -->
      <circle cx="218" cy="52" r="5" fill="#DC2626"/>
      <line x1="218" y1="57" x2="218" y2="66" stroke="#DC2626" stroke-width="3"/>
      <text x="218" y="44" text-anchor="middle" font-size="8.5" font-weight="700" fill="#B91C1C">Mert</text>
      <!-- Left height marker -->
      <line x1="42" y1="28" x2="42" y2="82" stroke="#0F172A" stroke-width="1" stroke-dasharray="2.5,2"/>
      <text x="38" y="58" text-anchor="end" font-size="8.5" font-weight="700" fill="#0F172A">√243 br</text>
      <!-- Right height marker -->
      <line x1="234" y1="68" x2="234" y2="82" stroke="#0F172A" stroke-width="1" stroke-dasharray="2.5,2"/>
      <text x="238" y="78" font-size="8.5" font-weight="700" fill="#0F172A">√27 br</text>
      <!-- Upward arrow on right -->
      <path d="M 244 62 Q 252 46 244 33" fill="none" stroke="#DC2626" stroke-width="1.4"/>
      <polygon points="244,30 240.5,36 247.5,35.5" fill="#DC2626"/>
    </svg>
    """


def svg_carpet_squares() -> str:
    return """
    <svg viewBox="0 0 280 96" class="q-svg" style="height:86px;">
      <!-- Big gray square carpet (side 84 -> 98=7u, 32=4u, 8=2u -> total 13u; u=6.46) -->
      <rect x="98" y="6" width="84" height="84" fill="#E2E8F0" stroke="#334155" stroke-width="1.5"/>
      <!-- Bottom-left square 98 (7u = 45.2) -->
      <rect x="98" y="44.8" width="45.2" height="45.2" fill="#93C5FD" stroke="#1E3A8A" stroke-width="1.2"/>
      <circle cx="120.6" cy="67.4" r="9.5" fill="#FFFFFF" stroke="#1E3A8A" stroke-width="1"/>
      <text x="120.6" y="70.8" text-anchor="middle" font-size="8.8" font-weight="700" fill="#1E3A8A">98</text>
      <!-- Middle square 32 (4u = 25.8) -->
      <rect x="143.2" y="19" width="25.8" height="25.8" fill="#86EFAC" stroke="#166534" stroke-width="1.2"/>
      <circle cx="156.1" cy="31.9" r="8" fill="#FFFFFF" stroke="#166534" stroke-width="1"/>
      <text x="156.1" y="35" text-anchor="middle" font-size="8.3" font-weight="700" fill="#166534">32</text>
      <!-- Top-right square 8 (2u = 13.0) -->
      <rect x="169" y="6" width="13" height="13" fill="#FDE047" stroke="#A16207" stroke-width="1.2"/>
      <text x="175.5" y="15.5" text-anchor="middle" font-size="8.2" font-weight="700" fill="#854D0E">8</text>
      <!-- Side caption -->
      <text x="192" y="52" font-size="8.4" fill="#334155">Birimler: cm²</text>
    </svg>
    """


def svg_polygon_roots() -> str:
    # (Pentagon 48) : (Pentagon 3) + (Square 64)
    return """
    <svg viewBox="0 0 280 58" class="q-svg" style="height:52px;">
      <!-- Pentagon 1 (48) -->
      <polygon points="56,6 82,24 72,52 40,52 30,24" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.6"/>
      <text x="56" y="36" text-anchor="middle" font-size="13" font-weight="700" fill="#1E3A8A">48</text>
      <!-- Division sign -->
      <text x="100" y="35" text-anchor="middle" font-size="16" font-weight="700" fill="#0F172A">:</text>
      <!-- Pentagon 2 (3) -->
      <polygon points="142,6 168,24 158,52 126,52 116,24" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.6"/>
      <text x="142" y="36" text-anchor="middle" font-size="13" font-weight="700" fill="#1E3A8A">3</text>
      <!-- Plus sign -->
      <text x="188" y="36" text-anchor="middle" font-size="16" font-weight="700" fill="#0F172A">+</text>
      <!-- Square (64) -->
      <rect x="208" y="11" width="42" height="42" fill="#ECFDF5" stroke="#047857" stroke-width="1.6"/>
      <text x="229" y="37" text-anchor="middle" font-size="13" font-weight="700" fill="#065F46">64</text>
    </svg>
    """


def svg_two_rects_area() -> str:
    return """
    <svg viewBox="0 0 286 80" class="q-svg" style="height:72px;">
      <!-- Green rectangle -->
      <rect x="16" y="24" width="88" height="48" fill="#86EFAC" stroke="#166534" stroke-width="1.3"/>
      <!-- 32^(1/2) cm with stacked fraction exponent -->
      <text x="44" y="18" font-size="10.5" font-weight="700" fill="#166534">32</text>
      <text x="61" y="9" text-anchor="middle" font-size="6.8" font-weight="700" fill="#166534">1</text>
      <line x1="57.5" y1="10.5" x2="64.5" y2="10.5" stroke="#166534" stroke-width="0.9"/>
      <text x="61" y="17.5" text-anchor="middle" font-size="6.8" font-weight="700" fill="#166534">2</text>
      <text x="68" y="18" font-size="9" font-weight="700" fill="#166534">cm</text>
      <text x="109" y="52" font-size="9.5" font-weight="700" fill="#166534">3√3 cm</text>

      <!-- Orange rectangle -->
      <rect x="164" y="24" width="76" height="48" fill="#FDBA74" stroke="#9A3412" stroke-width="1.3"/>
      <text x="202" y="18" text-anchor="middle" font-size="10" font-weight="700" fill="#9A3412">√27 cm</text>
      <!-- 8^(1/2) cm with stacked fraction exponent -->
      <text x="246" y="52" font-size="10.5" font-weight="700" fill="#9A3412">8</text>
      <text x="256" y="43" text-anchor="middle" font-size="6.8" font-weight="700" fill="#9A3412">1</text>
      <line x1="252.5" y1="44.5" x2="259.5" y2="44.5" stroke="#9A3412" stroke-width="0.9"/>
      <text x="256" y="51.5" text-anchor="middle" font-size="6.8" font-weight="700" fill="#9A3412">2</text>
      <text x="263" y="52" font-size="8.8" font-weight="700" fill="#9A3412">cm</text>
    </svg>
    """


def svg_shadows_ratio() -> str:
    return """
    <svg viewBox="0 0 280 94" class="q-svg" style="height:84px;">
      <!-- Ground -->
      <line x1="12" y1="74" x2="268" y2="74" stroke="#475569" stroke-width="1.3"/>
      <!-- Efe shadow -->
      <ellipse cx="66" cy="74" rx="34" ry="4.5" fill="#64748B" opacity="0.65"/>
      <text x="66" y="88" text-anchor="middle" font-size="8.8" font-weight="700" fill="#334155">√48 br</text>
      <!-- Efe figure -->
      <circle cx="96" cy="20" r="6" fill="#1E3A8A"/>
      <rect x="90" y="27" width="12" height="24" rx="3" fill="#1E3A8A"/>
      <line x1="93" y1="51" x2="93" y2="74" stroke="#1E3A8A" stroke-width="3"/>
      <line x1="99" y1="51" x2="99" y2="74" stroke="#1E3A8A" stroke-width="3"/>
      <text x="96" y="11" text-anchor="middle" font-size="9" font-weight="700" fill="#1E3A8A">Efe</text>
      <!-- Efe height bracket -->
      <line x1="112" y1="14" x2="112" y2="74" stroke="#1D4ED8" stroke-width="1" stroke-dasharray="2.5,2"/>
      <text x="116" y="46" font-size="8.8" font-weight="700" fill="#1D4ED8">√192 br</text>

      <!-- Can shadow -->
      <ellipse cx="192" cy="74" rx="28" ry="4.5" fill="#64748B" opacity="0.65"/>
      <text x="192" y="88" text-anchor="middle" font-size="8.8" font-weight="700" fill="#334155">√32 br</text>
      <!-- Can figure -->
      <circle cx="218" cy="28" r="5.5" fill="#0F766E"/>
      <rect x="212.5" y="34" width="11" height="20" rx="3" fill="#0F766E"/>
      <line x1="215.5" y1="54" x2="215.5" y2="74" stroke="#0F766E" stroke-width="2.8"/>
      <line x1="220.5" y1="54" x2="220.5" y2="74" stroke="#0F766E" stroke-width="2.8"/>
      <text x="218" y="19" text-anchor="middle" font-size="9" font-weight="700" fill="#0F766E">Can</text>
      <!-- Can height bracket -->
      <line x1="234" y1="22" x2="234" y2="74" stroke="#0F766E" stroke-width="1" stroke-dasharray="2.5,2"/>
      <text x="242" y="51" font-size="10.5" font-weight="800" fill="#DC2626">?</text>
    </svg>
    """


DIAGRAM_REGISTRY = {
    "hinge_5_7_h3": lambda: svg_hinge(5, 7, 3),
    "hinge_8_10_h5": lambda: svg_hinge(8, 10, 5),
    "arsa_147": lambda: svg_arsa_three("147 m²", "① = 42 m², ② = kare", equal_bottom=False),
    "arsa_192": lambda: svg_arsa_three("192 m²", "② ve ③ eş kare", equal_bottom=True),
    "arsa_125": lambda: svg_arsa_three("125 m²", "① = 25 m², ② = kare", equal_bottom=False),
    "rect_add_tiles": lambda: svg_rect_add_tiles("6 - 3√2", "6 - 2√2", "√2"),
    "rect_add_tiles_7": lambda: svg_rect_add_tiles("10 - 3√7", "10 - √7", "√7"),
    "rulers_alfa_beta": lambda: svg_two_rulers(
        5, 2, "√20", "alfa", "#FFEDD5", "#9A3412",
        10, 4, "√128", "beta", "#E0F2FE", "#075985",
        3, "Kalem (3 bölme)"
    ),
    "rulers_mila_sena": lambda: svg_two_rulers(
        3, 1, "√18", "mila", "#FEF9C3", "#A16207",
        9, 3, "√72", "sena", "#DCFCE7", "#166534",
        2, "Şerit (2 bölme)"
    ),
    "stairs_height": svg_stairs_height,
    "venn_number_sets": svg_venn_number_sets,
    "seesaw_root": svg_seesaw_root,
    "rod_measure_rulers": svg_rod_measure_rulers,
    "carpet_squares": svg_carpet_squares,
    "polygon_roots": svg_polygon_roots,
    "two_rects_area": svg_two_rects_area,
    "shadows_ratio": svg_shadows_ratio,
}


def render_table_html(table_data: list[list[str]]) -> str:
    rows = []
    for r_idx, row in enumerate(table_data):
        tag = "th" if r_idx == 0 else "td"
        cells = "".join(f"<{tag}>{cell}</{tag}>" for cell in row)
        rows.append(f"<tr>{cells}</tr>")
    return f'<table class="q-table">{"".join(rows)}</table>'


def render_question_card(q: dict) -> str:
    q_no = q["no"]
    diag_html = ""
    if q.get("diagram"):
        d_key = q["diagram"]
        assert d_key in DIAGRAM_REGISTRY, f"Missing diagram SVG: {d_key}"
        diag_html = f'<div class="q-diagram">{DIAGRAM_REGISTRY[d_key]()}</div>'

    tbl_html = ""
    if q.get("table_data"):
        tbl_html = render_table_html(q["table_data"])

    opts = q["options"]
    plain_lens = [
        len(re.sub(r"\$|\\dfrac|\\frac|\\sqrt|\\mathbb|\\overline|\\cdot|\\text|\\;|\\mid|\{|\}|\\", "", o[1]))
        for o in opts
    ]
    is_vertical = bool(q.get("options_vertical")) or max(plain_lens) > 19

    if is_vertical:
        opts_html = '<div class="opts-vertical">' + "".join(
            f'<div class="opt-item"><span class="opt-letter">{o[0]})</span> <span class="opt-val">{o[1]}</span></div>'
            for o in opts
        ) + "</div>"
    else:
        opts_html = '<div class="opts-grid">' + "".join(
            f'<div class="opt-item"><span class="opt-letter">{o[0]})</span> <span class="opt-val">{o[1]}</span></div>'
            for o in opts
        ) + "</div>"

    return f"""
    <div class="q-card">
      {diag_html}
      {tbl_html}
      <div class="q-stem">
        <span class="q-num">{q_no}.</span>
        <div class="q-text">{q["text"]}</div>
      </div>
      {opts_html}
      <div class="workspace">
        <span class="ws-label">Çözüm / İşlem:</span>
      </div>
    </div>
    """


def split_day_into_3_pages(day_qs: list[dict]) -> list[tuple[list[dict], list[dict]]]:
    """
    Distribute a 15-question daily test cleanly into 3 A4 pages (5 questions per page).
    Each page gets (left_col_qs, right_col_qs) where the column containing rich diagrams/tables
    gets 2 spacious slots (~125mm each) and the other column gets 3 clean slots (~82mm each).
    """
    assert len(day_qs) == 15
    pages = []
    for p_idx in range(3):
        chunk = day_qs[p_idx * 5 : (p_idx + 1) * 5]
        # Score first 2 vs last 2 for diagram/vertical height to choose (3, 2) vs (2, 3)
        weight = lambda q: (3 if q.get("diagram") else 0) + (2 if q.get("table_data") else 0) + (1.5 if q.get("options_vertical") else 0)
        w_first2 = sum(weight(q) for q in chunk[:2])
        w_last2 = sum(weight(q) for q in chunk[3:])
        if w_first2 > w_last2:
            pages.append((chunk[:2], chunk[2:]))
        else:
            pages.append((chunk[:3], chunk[3:]))
    return pages


def build_exam_html(days_list: list[int], is_master: bool) -> str:
    katex_css = (KATEX_DIR / "katex.min.css").as_uri()
    katex_js = (KATEX_DIR / "katex.min.js").as_uri()
    auto_render_js = (KATEX_DIR / "contrib" / "auto-render.min.js").as_uri()

    pages_html = []
    global_page_no = 0
    total_pages = len(days_list) * 3

    for d in days_list:
        day_qs = [q for q in QUESTIONS_ARALIK_19_25 if q["day"] == d]
        day_label, day_desc = TEST_INFO[d]
        day_pages = split_day_into_3_pages(day_qs)

        for local_p, (left_qs, right_qs) in enumerate(day_pages, 1):
            global_page_no += 1
            if local_p == 1:
                header_html = f"""
                <div class="exam-banner">
                  <div class="banner-top">
                    <div class="banner-title">{MAIN_TITLE}</div>
                    <div class="banner-badge">TEST {d}</div>
                  </div>
                  <div class="banner-sub">{day_label} &nbsp;|&nbsp; {day_desc}</div>
                </div>
                <div class="student-strip">
                  <span><b>Öğrenci:</b> Emir Uysal</span>
                  <span><b>Soru Sayısı:</b> 15 Çoktan Seçmeli</span>
                  <span><b>Doğru:</b> _____ &nbsp; <b>Yanlış:</b> _____ &nbsp; <b>Boş:</b> _____</span>
                </div>
                """
            else:
                header_html = f"""
                <div class="exam-mini-header">
                  <span class="mh-title">{MAIN_TITLE}</span>
                  <span class="mh-sub">{day_label} — Test {d}</span>
                </div>
                """

            left_html = "".join(render_question_card(q) for q in left_qs)
            right_html = "".join(render_question_card(q) for q in right_qs)

            page_block = f"""
            <section class="a4-page">
              {header_html}
              <div class="two-col">
                <div class="col col-left">{left_html}</div>
                <div class="col-divider"></div>
                <div class="col col-right">{right_html}</div>
              </div>
              <div class="exam-footer">
                <span>{MAIN_TITLE} &nbsp;•&nbsp; Maarif Modeli Matematik</span>
                <span class="footer-page">Sayfa {global_page_no} / {total_pages}</span>
              </div>
            </section>
            """
            pages_html.append(page_block)

    return f"""<!DOCTYPE html>
<html lang="tr">
<head>
  <meta charset="UTF-8"/>
  <title>{MAIN_TITLE}</title>
  <link rel="stylesheet" href="{katex_css}"/>
  <script src="{katex_js}"></script>
  <script src="{auto_render_js}"></script>
  <style>
    @page {{
      size: A4 portrait;
      margin: 0;
    }}
    * {{
      box-sizing: border-box;
      -webkit-print-color-adjust: exact !important;
      print-color-adjust: exact !important;
    }}
    html, body {{
      margin: 0;
      padding: 0;
      background: #FFFFFF;
      font-family: 'Segoe UI', 'Calibri', Arial, sans-serif;
      color: #0F172A;
    }}
    .a4-page {{
      width: 210mm;
      height: 297mm;
      padding: 9mm 10mm 8.5mm 10mm;
      display: flex;
      flex-direction: column;
      page-break-after: always;
      break-after: page;
      overflow: hidden;
      background: #FFFFFF;
    }}
    .a4-page:last-child {{
      page-break-after: auto;
      break-after: auto;
    }}

    /* Banner on Page 1 of each test */
    .exam-banner {{
      background: linear-gradient(135deg, #172554 0%, #1E3A8A 55%, #1D4ED8 100%);
      color: #FFFFFF;
      border-radius: 6px;
      padding: 7px 14px 7px 14px;
      margin-bottom: 5px;
      flex-shrink: 0;
    }}
    .banner-top {{
      display: flex;
      align-items: center;
      justify-content: space-between;
    }}
    .banner-title {{
      font-size: 13pt;
      font-weight: 800;
      letter-spacing: 0.4px;
    }}
    .banner-badge {{
      background: #FEF08A;
      color: #172554;
      font-size: 9pt;
      font-weight: 800;
      padding: 2px 9px;
      border-radius: 999px;
      letter-spacing: 0.5px;
    }}
    .banner-sub {{
      font-size: 8.3pt;
      color: #DBEAFE;
      margin-top: 2px;
      font-weight: 500;
    }}
    .student-strip {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 8pt;
      color: #334155;
      background: #F8FAFC;
      border: 1px solid #CBD5E1;
      border-radius: 4px;
      padding: 3.5px 10px;
      margin-bottom: 6px;
      flex-shrink: 0;
    }}

    /* Mini header on pages 2-3 */
    .exam-mini-header {{
      background: #1E3A8A;
      color: #FFFFFF;
      border-radius: 4px;
      padding: 4.5px 11px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 6px;
      flex-shrink: 0;
    }}
    .mh-title {{
      font-size: 8.5pt;
      font-weight: 800;
      letter-spacing: 0.3px;
    }}
    .mh-sub {{
      font-size: 8pt;
      color: #DBEAFE;
      font-weight: 500;
    }}

    /* Two-column exam grid */
    .two-col {{
      flex: 1;
      display: flex;
      min-height: 0;
      gap: 0;
    }}
    .col {{
      flex: 1;
      display: flex;
      flex-direction: column;
      min-width: 0;
    }}
    .col-left {{
      padding-right: 4.5mm;
    }}
    .col-right {{
      padding-left: 4.5mm;
    }}
    .col-divider {{
      width: 0;
      border-left: 1px dashed #94A3B8;
      flex-shrink: 0;
      margin: 2px 0;
    }}

    /* Question card */
    .q-card {{
      flex: 1;
      display: flex;
      flex-direction: column;
      border-bottom: 1px solid #CBD5E1;
      padding-top: 4px;
      padding-bottom: 4px;
      margin-bottom: 4px;
      min-height: 0;
    }}
    .q-card:last-child {{
      border-bottom: none;
      margin-bottom: 0;
    }}

    .q-diagram {{
      display: flex;
      justify-content: center;
      margin-bottom: 4px;
    }}
    .q-svg {{
      max-width: 100%;
      width: auto;
      display: block;
    }}

    .q-table {{
      width: 92%;
      margin: 0 auto 5px auto;
      border-collapse: collapse;
      font-size: 8.2pt;
    }}
    .q-table th {{
      background: #E0E7FF;
      color: #1E3A8A;
      font-weight: 700;
      border: 1px solid #94A3B8;
      padding: 2.5px 5px;
      text-align: center;
    }}
    .q-table td {{
      background: #F8FAFC;
      border: 1px solid #94A3B8;
      padding: 2.5px 5px;
      text-align: center;
      color: #0F172A;
    }}

    .q-stem {{
      display: flex;
      align-items: baseline;
      gap: 5px;
      font-size: 9pt;
      line-height: 1.46;
      color: #0F172A;
      margin-bottom: 5px;
    }}
    .q-num {{
      font-weight: 800;
      color: #1E3A8A;
      min-width: 19px;
      flex-shrink: 0;
    }}
    .q-text {{
      flex: 1;
      min-width: 0;
    }}
    .q-text .katex-display {{
      margin: 5px 0 5px 0 !important;
      text-align: center;
    }}

    /* Options */
    .opts-grid {{
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      column-gap: 6px;
      row-gap: 4px;
      padding-left: 22px;
      font-size: 8.7pt;
      line-height: 1.38;
      margin-bottom: 4px;
    }}
    .opts-vertical {{
      display: flex;
      flex-direction: column;
      gap: 3px;
      padding-left: 22px;
      font-size: 8.4pt;
      line-height: 1.36;
      margin-bottom: 4px;
    }}
    .opt-item {{
      display: flex;
      align-items: baseline;
      gap: 4px;
      color: #1E293B;
    }}
    .opt-letter {{
      font-weight: 800;
      color: #0F172A;
      flex-shrink: 0;
    }}

    /* Student solving workspace */
    .workspace {{
      flex: 1;
      min-height: 18mm;
      padding-left: 22px;
      padding-top: 2px;
    }}
    .ws-label {{
      font-size: 7.2pt;
      font-style: italic;
      color: #94A3B8;
    }}

    /* KaTeX typography polish */
    .katex {{
      font-size: 1.03em !important;
      color: #0F172A;
    }}
    .katex-display > .katex {{
      font-size: 1.06em !important;
    }}

    /* Footer */
    .exam-footer {{
      border-top: 1px solid #CBD5E1;
      padding-top: 3.5px;
      margin-top: 4px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 7.8pt;
      color: #475569;
      flex-shrink: 0;
    }}
    .footer-page {{
      font-weight: 700;
      color: #1E3A8A;
    }}
  </style>
</head>
<body>
  {"".join(pages_html)}
  <script>
    document.addEventListener("DOMContentLoaded", function() {{
      renderMathInElement(document.body, {{
        delimiters: [
          {{left: "$$", right: "$$", display: true}},
          {{left: "$", right: "$", display: false}}
        ],
        throwOnError: true,
        strict: false
      }});
      window.__KATEX_DONE__ = true;
    }});
  </script>
</body>
</html>
"""


def render_html_to_pdf(browser, html_content: str, html_path: Path, pdf_path: Path):
    html_path.write_text(html_content, encoding="utf-8")
    page = browser.new_page()
    errors = []
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.goto(html_path.as_uri(), wait_until="load")
    page.wait_for_function("window.__KATEX_DONE__ === true", timeout=15000)
    page.evaluate("() => document.fonts.ready")

    katex_err_count = page.evaluate("() => document.querySelectorAll('.katex-error').length")
    if errors or katex_err_count > 0:
        raise RuntimeError(f"KaTeX/JS error in {pdf_path.name}: js={errors}, katex_errors={katex_err_count}")

    # Check if any page overflows its 297mm box!
    overflow_info = page.evaluate("""() => {
      const res = [];
      document.querySelectorAll('.a4-page').forEach((el, idx) => {
        const diff = el.scrollHeight - el.clientHeight;
        if (diff > 2) res.push({page: idx + 1, overflow_px: diff});
      });
      return res;
    }""")
    if overflow_info:
        print(f"[WARN] Overflow detected in {pdf_path.name}: {overflow_info}")

    page.pdf(
        path=str(pdf_path),
        format="A4",
        print_background=True,
        margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
        prefer_css_page_size=True,
    )
    page.close()


def main():
    letters = ["A", "B", "C", "D", "E"]
    assert len(QUESTIONS_ARALIK_19_25) == 105

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=CHROME_PATH)

        # 1. Generate 7 individual daily 15-question test PDFs
        for day in range(1, 8):
            day_qs = [q for q in QUESTIONS_ARALIK_19_25 if q["day"] == day]
            counts = {L: sum(1 for q in day_qs if q["answer"] == L) for L in letters}
            q_start, q_end = day_qs[0]["no"], day_qs[-1]["no"]
            pdf_name = f"19-25_ARALIK_MUFIT_HOCA_TEST_{day}_(Sorular_{q_start}-{q_end}).pdf"
            html_str = build_exam_html([day], is_master=False)
            render_html_to_pdf(
                browser,
                html_str,
                TMP_HTML_DIR / f"test_{day}.html",
                BASE_DIR / pdf_name,
            )
            print(f"Created Test {day} PDF: {pdf_name} | Dist: {counts}")

        # 2. Generate combined master PDF (all 7 tests = 105 questions = 21 pages)
        master_name = "19-25_ARALIK_MUFIT_HOCA_ODEVLER.pdf"
        master_html = build_exam_html(list(range(1, 8)), is_master=True)
        render_html_to_pdf(
            browser,
            master_html,
            TMP_HTML_DIR / "master_19_25_aralik.html",
            BASE_DIR / master_name,
        )
        print(f"Created Master PDF: {master_name}")
        browser.close()

    # Render preview PNGs using PyMuPDF so we can inspect visually
    import fitz
    doc = fitz.open(str(BASE_DIR / master_name))
    print(f"Master PDF total pages: {len(doc)}")
    assert len(doc) == 21, f"Expected 21 pages, got {len(doc)}"
    preview_dir = BASE_DIR / "extracted_pages_analysis" / "previews_aralik_19_25"
    preview_dir.mkdir(parents=True, exist_ok=True)
    for idx in range(len(doc)):
        doc[idx].get_pixmap(dpi=140).save(str(preview_dir / f"p{idx+1:02d}.png"))
    print(f"Saved {len(doc)} preview images to {preview_dir}")


if __name__ == "__main__":
    main()
