# -*- coding: utf-8 -*-
r"""
19-25 ARALIK ARASI MÜFİT HOCA ÖDEVLER
Maarif_Video_Ders_Kitabi Sayfa [34-38] (Köklü Eşlenik, Köklü Bağlam Temelli Sorular,
Sayı Kümeleri ve Gerçek Sayıların Gösteriminde Küme Sembol ve İşlemleri) +
Üslü İfadeler ve Köklü İfadeler Sarmal Tekrarı.
Günlük 15 soru × 7 gün (19–25 Aralık 2026) = 105 tamamen özgün çoktan seçmeli soru.
"""

TEST_INFO = {
    1: ("1. GÜN (19 ARALIK 2026 CUMARTESİ)", "Test 1 (Sorular 1 – 15) | Sayı Kümeleri, Köklü Eşlenik & Üslü Sarmal"),
    2: ("2. GÜN (20 ARALIK 2026 PAZAR)", "Test 2 (Sorular 16 – 30) | Ortak Özellik, Köklü Cetvel & Üslü Denklemler"),
    3: ("3. GÜN (21 ARALIK 2026 PAZARTESİ)", "Test 3 (Sorular 31 – 45) | Küme İşlemleri, İç İçe Kökler & Basamak Analizi"),
    4: ("4. GÜN (22 ARALIK 2026 SALI)", "Test 4 (Sorular 46 – 60) | Alt Küme, Köklü Alan-Çevre & Bilimsel Gösterim"),
    5: ("5. GÜN (23 ARALIK 2026 ÇARŞAMBA)", "Test 5 (Sorular 61 – 75) | Kesişim-Birleşim, Eşlenik & Üslü Sıralama"),
    6: ("6. GÜN (24 ARALIK 2026 PERŞEMBE)", "Test 6 (Sorular 76 – 90) | Fark-Tümleyen, Çokgen/Gölge Kökleri & Üslü İşlemler"),
    7: ("7. GÜN (25 ARALIK 2026 CUMA)", "Test 7 (Sorular 91 – 105) | Büyük Hafta Sonu Sentez Denemesi"),
}

QUESTIONS_ARALIK_19_25 = [
    # =========================================================================
    # TEST 1 (19 ARALIK 2026 CUMARTESİ) — SORULAR 1 - 15
    # =========================================================================
    {
        "no": 1,
        "day": 1,
        "topic": "Üslü İfadelerde İşaret ve Bölme",
        "text": (
            r"$$\dfrac{(-2)^{-3} \cdot 8^4 \cdot (-4)^2}{(-16)^{-1} \cdot 2^9}$$"
            r"<b>işleminin sonucu aşağıdakilerden hangisidir?</b>"
        ),
        "options": [
            ("A", r"$-2^8$"),
            ("B", r"$-2^7$"),
            ("C", r"$2^7$"),
            ("D", r"$2^8$"),
            ("E", r"$2^9$"),
        ],
        "answer": "D",
    },
    {
        "no": 2,
        "day": 1,
        "topic": "Üslü İfadelerde Toplama-Çıkarma ve Denklem",
        "text": (
            r"$3^{x+2} - 3^{x+1} + 3^x = 189$<br/>"
            r"denklemini sağlayan $x$ gerçek sayısı için <b>$x^{x-1} + (x-1)^x$ ifadesinin değeri kaçtır?</b>"
        ),
        "options": [
            ("A", r"$13$"),
            ("B", r"$15$"),
            ("C", r"$17$"),
            ("D", r"$19$"),
            ("E", r"$23$"),
        ],
        "answer": "C",
    },
    {
        "no": 3,
        "day": 1,
        "topic": "Üslü İfadeler ve Bilimsel Gösterim",
        "text": (
            r"Bir güneş enerjisi santralinde bulunan $2{,}5 \cdot 10^4$ adet panelin her biri günde ortalama $1{,}6 \cdot 10^3\text{ Wh}$ elektrik üretmektedir.<br/>"
            r"<b>Buna göre bu santralin $10$ günde ürettiği toplam elektrik enerjisinin kWh cinsinden bilimsel gösterimi aşağıdakilerden hangisidir?</b> ($1\text{ kWh} = 10^3\text{ Wh}$)"
        ),
        "options": [
            ("A", r"$4 \cdot 10^4$"),
            ("B", r"$4 \cdot 10^5$"),
            ("C", r"$4 \cdot 10^6$"),
            ("D", r"$2{,}5 \cdot 10^5$"),
            ("E", r"$1{,}6 \cdot 10^6$"),
        ],
        "answer": "B",
    },
    {
        "no": 4,
        "day": 1,
        "topic": "Köklü İfadelerde Toplama-Çıkarma (Üslü Gösterim)",
        "text": (
            r"$75^{\frac{1}{2}} + 108^{\frac{1}{2}} - 4 \cdot 27^{\frac{1}{2}} + \sqrt{12}$<br/>"
            r"<b>işleminin sonucu aşağıdakilerden hangisidir?</b>"
        ),
        "options": [
            ("A", r"$\sqrt{3}$"),
            ("B", r"$2\sqrt{3}$"),
            ("C", r"$3\sqrt{3}$"),
            ("D", r"$4\sqrt{3}$"),
            ("E", r"$5\sqrt{3}$"),
        ],
        "answer": "A",
    },
    {
        "no": 5,
        "day": 1,
        "topic": "Köklü İfadelerde Eşlenik ve Payda Rasyonelleştirme (Sayfa 34)",
        "text": (
            r"$$\dfrac{12}{\sqrt{7} - 1} + \dfrac{6}{\sqrt{7} + 1} - \dfrac{21}{\sqrt{7}}$$"
            r"<b>işleminin sonucu kaçtır?</b>"
        ),
        "options": [
            ("A", r"$-1$"),
            ("B", r"$0$"),
            ("C", r"$1$"),
            ("D", r"$3$"),
            ("E", r"$\sqrt{7}$"),
        ],
        "answer": "C",
    },
    {
        "no": 6,
        "day": 1,
        "topic": "Eşlenik Kuvvet ve İç İçe Eşlenik Çarpımı (Sayfa 34)",
        "text": (
            r"$(\sqrt{6} - \sqrt{5})^{11} \cdot (\sqrt{6} + \sqrt{5})^{12} - \sqrt{5 - \sqrt{19}} \cdot \sqrt{5 + \sqrt{19}}$<br/>"
            r"<b>işleminin sonucu aşağıdakilerden hangisidir?</b>"
        ),
        "options": [
            ("A", r"$1$"),
            ("B", r"$\sqrt{5}$"),
            ("C", r"$\sqrt{6}$"),
            ("D", r"$2\sqrt{5}$"),
            ("E", r"$\sqrt{6} + \sqrt{5}$"),
        ],
        "answer": "B",
    },
    {
        "no": 7,
        "day": 1,
        "topic": "Köklü Çarpımı Tam Sayı Yapan Değerler (Sayfa 35)",
        "text": (
            r"$A$ pozitif bir tam sayı olmak üzere, $\sqrt{75} \cdot \sqrt{A}$ çarpımının sonucunun bir tam sayı olduğu bilinmektedir.<br/>"
            r"<b>$A < 150$ olduğuna göre, $A$'nın alabileceği kaç farklı değer vardır?</b>"
        ),
        "options": [
            ("A", r"$5$"),
            ("B", r"$6$"),
            ("C", r"$7$"),
            ("D", r"$8$"),
            ("E", r"$9$"),
        ],
        "answer": "C",
    },
    {
        "no": 8,
        "day": 1,
        "topic": "Ortak Özellik Yöntemi ile Küme Elemanları Toplamı (Sayfa 37)",
        "text": (
            r"$A = \{x \mid -1 < x \leq 4,\; x \in \mathbb{Z}\}$<br/>"
            r"$B = \{y \mid y = 3x - 2,\; x \in A\}$<br/>"
            r"kümeleri veriliyor. <b>Buna göre $B$ kümesinin elemanları toplamı kaçtır?</b>"
        ),
        "options": [
            ("A", r"$14$"),
            ("B", r"$16$"),
            ("C", r"$18$"),
            ("D", r"$19$"),
            ("E", r"$20$"),
        ],
        "answer": "E",
    },
    {
        "no": 9,
        "day": 1,
        "topic": "Ortak Özellik Yöntemi ve Terim Sayısı (Sayfa 37)",
        "text": (
            r"$K = \{x \mid 42 < x \leq 210,\; x = 6k,\; k \in \mathbb{N}\}$<br/>"
            r"<b>kümesinin eleman sayısı $s(K)$ kaçtır?</b>"
        ),
        "options": [
            ("A", r"$27$"),
            ("B", r"$28$"),
            ("C", r"$29$"),
            ("D", r"$30$"),
            ("E", r"$31$"),
        ],
        "answer": "B",
    },
    {
        "no": 10,
        "day": 1,
        "topic": "Sayı Kümeleri Sınıflandırması — Üslü & Köklü (Sayfa 38)",
        "text": (
            r"Aşağıda verilen sayılardan kaç tanesi <b>rasyonel sayılar ($\mathbb{Q}$)</b> kümesinin bir elemanıdır?<br/>"
            r"$-\dfrac{5}{3},\quad \sqrt{25},\quad \sqrt{18},\quad 2^{-3},\quad 1{,}\overline{4},\quad \pi,\quad \sqrt[3]{-8},\quad 0$"
        ),
        "options": [
            ("A", r"$3$"),
            ("B", r"$4$"),
            ("C", r"$5$"),
            ("D", r"$6$"),
            ("E", r"$7$"),
        ],
        "answer": "D",
    },
    {
        "no": 11,
        "day": 1,
        "topic": "Sayı Kümelerinde İşlem Seçimi (Sayfa 38)",
        "text": (
            r"$9 \;\square\; (-3) \in \mathbb{N}$<br/>"
            r"ifadesinin doğru olabilmesi için $\square$ yerine toplama ($+$), çıkarma ($-$), çarpma ($\cdot$) ve bölme ($:$) işlemlerinden <b>hangileri yazılabilir?</b>"
        ),
        "options": [
            ("A", r"$+$ ve $-$"),
            ("B", r"Yalnız $+$"),
            ("C", r"Yalnız $-$"),
            ("D", r"$+$ ve $:$"),
            ("E", r"$+$, $-$ ve $:$"),
        ],
        "answer": "A",
    },
    {
        "no": 12,
        "day": 1,
        "topic": "Sayı Kümeleri Alt Küme ve Kapsama İlişkisi (Sayfa 38-39)",
        "text": (
            r"Sayı kümeleri için aşağıda verilen ifadelerden hangisi <b>yanlıştır</b>?"
        ),
        "options": [
            ("A", r"$\mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q}$"),
            ("B", r"$\mathbb{Q} \cup \mathbb{Q}' = \mathbb{R}$"),
            ("C", r"$\mathbb{Q} \cap \mathbb{Q}' = \varnothing$"),
            ("D", r"$\mathbb{Z}^- \subset \mathbb{R}$"),
            ("E", r"Her gerçek sayı aynı zamanda bir rasyonel sayıdır."),
        ],
        "options_vertical": True,
        "answer": "E",
    },
    {
        "no": 13,
        "day": 1,
        "topic": "Kümelerde Fark ve Tümleyen Eleman Sayısı (Sayfa 40)",
        "text": (
            r"$A = \{x \mid 5 < x < 23,\; x = 3k,\; k \in \mathbb{N}\}$<br/>"
            r"$B = \{x \mid 10 \leq x \leq 26,\; x = 2k,\; k \in \mathbb{N}\}$<br/>"
            r"kümeleri veriliyor. <b>Buna göre $s(B \setminus A) + s(A \cap B')$ toplamı kaçtır?</b>"
        ),
        "options": [
            ("A", r"$8$"),
            ("B", r"$9$"),
            ("C", r"$10$"),
            ("D", r"$11$"),
            ("E", r"$13$"),
        ],
        "answer": "D",
    },
    {
        "no": 14,
        "day": 1,
        "topic": "Sayı Doğrusunda Menteşeli Doğru Parçası ve Eşlenik (Sayfa 34)",
        "diagram": "hinge_5_7_h3",
        "text": (
            r"Şekilde $K$ noktası sayı doğrusunda $5$'e sabitlenmiş $[KL]$ doğru parçasının $L$ ucu sayı doğrusuna $3$ birim dik uzaklıkta olup dik izdüşümü $7$ noktasındadır.<br/>"
            r"<b>$[KL]$ doğru parçası $K$ noktası etrafında oklar yönünde sayı doğrusu ile çakıştırıldığında $L$ ucuna denk gelen iki sayının çarpımı kaçtır?</b>"
        ),
        "options": [
            ("A", r"$12$"),
            ("B", r"$14$"),
            ("C", r"$16$"),
            ("D", r"$18$"),
            ("E", r"$20$"),
        ],
        "answer": "A",
    },
    {
        "no": 15,
        "day": 1,
        "topic": "Karesel Arsayı Üç Bölüme Ayırma Problemi (Sayfa 35)",
        "diagram": "arsa_147",
        "text": (
            r"Alanı $147\text{ m}^2$ olan karesel arsa şekildeki gibi ①, ② ve ③ numaralı üç bölüme ayrılmıştır. Mimar ① numaralı bölümün alanını $42\text{ m}^2$, ② numaralı bölümü ise <b>kare</b> olarak planlamıştır.<br/>"
            r"<b>Buna göre ③ numaralı bölümün çevresi kaç metredir?</b>"
        ),
        "options": [
            ("A", r"$8\sqrt{3}$"),
            ("B", r"$10\sqrt{3}$"),
            ("C", r"$11\sqrt{3}$"),
            ("D", r"$12\sqrt{3}$"),
            ("E", r"$14\sqrt{3}$"),
        ],
        "answer": "E",
    },

    # =========================================================================
    # TEST 2 (20 ARALIK 2026 PAZAR) — SORULAR 16 - 30
    # =========================================================================
    {
        "no": 16,
        "day": 2,
        "topic": "Üslü İfadelerde Birbiri Türünden Yazma",
        "text": (
            r"$2^x = a$ ve $5^x = b$ olmak üzere,<br/>"
            r"<b>$400^x$ ifadesinin $a$ ve $b$ türünden eşiti aşağıdakilerden hangisidir?</b>"
        ),
        "options": [
            ("A", r"$a^2 \cdot b^4$"),
            ("B", r"$a^3 \cdot b^2$"),
            ("C", r"$a^4 \cdot b^2$"),
            ("D", r"$a^4 \cdot b^3$"),
            ("E", r"$a^2 \cdot b^3$"),
        ],
        "answer": "C",
    },
    {
        "no": 17,
        "day": 2,
        "topic": "Üslü Denklemler ve Üslerin Eşitliği",
        "text": (
            r"$a$ ve $b$ birer tam sayı olmak üzere,<br/>"
            r"$3^{a - 2b + 5} = 5^{2a + b - 10}$<br/>"
            r"eşitliği sağlanmaktadır. <b>Buna göre $a \cdot b$ çarpımı kaçtır?</b>"
        ),
        "options": [
            ("A", r"$12$"),
            ("B", r"$15$"),
            ("C", r"$18$"),
            ("D", r"$20$"),
            ("E", r"$24$"),
        ],
        "answer": "A",
    },
    {
        "no": 18,
        "day": 2,
        "topic": "Üslü İfadelerde Basamak Sayısı",
        "text": (
            r"$25^7 \cdot 16^4 \cdot 3$<br/>"
            r"<b>sayısı kaç basamaklı bir doğal sayıdır?</b>"
        ),
        "options": [
            ("A", r"$12$"),
            ("B", r"$13$"),
            ("C", r"$14$"),
            ("D", r"$15$"),
            ("E", r"$16$"),
        ],
        "answer": "E",
    },
    {
        "no": 19,
        "day": 2,
        "topic": "Köklü İfadelerde Çarpma-Bölme (Ondalık & Kesir)",
        "text": (
            r"$$\dfrac{\sqrt{1{,}96} + \sqrt{0{,}64}}{\sqrt[3]{0{,}027} + \sqrt{1 - \dfrac{36}{100}}}$$"
            r"<b>işleminin sonucu kaçtır?</b>"
        ),
        "options": [
            ("A", r"$\dfrac{3}{2}$"),
            ("B", r"$2$"),
            ("C", r"$\dfrac{5}{2}$"),
            ("D", r"$3$"),
            ("E", r"$\dfrac{7}{2}$"),
        ],
        "answer": "B",
    },
    {
        "no": 20,
        "day": 2,
        "topic": "Köklü İfadenin Çarpma İşlemine Göre Tersi (Sayfa 34)",
        "text": (
            r"$\sqrt{11} - \sqrt{6}$ sayısının çarpma işlemine göre tersi $A$, $\sqrt{11} + \sqrt{6}$ sayısının çarpma işlemine göre tersi $B$'dir.<br/>"
            r"<b>Buna göre $A + B$ toplamı aşağıdakilerden hangisidir?</b>"
        ),
        "options": [
            ("A", r"$\dfrac{2\sqrt{11}}{5}$"),
            ("B", r"$\dfrac{2\sqrt{6}}{5}$"),
            ("C", r"$\dfrac{\sqrt{11}}{5}$"),
            ("D", r"$2\sqrt{11}$"),
            ("E", r"$\dfrac{2\sqrt{11}}{17}$"),
        ],
        "answer": "A",
    },
    {
        "no": 21,
        "day": 2,
        "topic": "Paydada Ortak Parantez ve Küpkök Eşleniği (Sayfa 34)",
        "text": (
            r"$$\dfrac{\sqrt{14} - \sqrt{6}}{\sqrt{7} - \sqrt{3}} + \dfrac{6}{\sqrt[3]{9}}$$"
            r"<b>işleminin sonucu aşağıdakilerden hangisidir?</b>"
        ),
        "options": [
            ("A", r"$\sqrt{2} + \sqrt[3]{3}$"),
            ("B", r"$\sqrt{2} + 2\sqrt[3]{3}$"),
            ("C", r"$2\sqrt{2} + \sqrt[3]{3}$"),
            ("D", r"$\sqrt{2} + 3\sqrt[3]{3}$"),
            ("E", r"$\sqrt{2} + 2\sqrt[3]{9}$"),
        ],
        "answer": "B",
    },
    {
        "no": 22,
        "day": 2,
        "topic": "İrrasyonel Çarpımın Rasyonel Olma Önermesi (Sayfa 33)",
        "table_data": [
            ["Öncül", "$x$", "$y$"],
            ["I", r"$\sqrt{12}$", r"$5\sqrt{3}$"],
            ["II", r"$2\sqrt{8}$", r"$\sqrt{18}$"],
            ["III", r"$\sqrt{20}$", r"$\sqrt{40}$"],
        ],
        "text": (
            r"<i>\"$x$ ve $y$ irrasyonel sayılar olduğu hâlde $x \cdot y$ çarpımı rasyonel sayı olabilir.\"</i><br/>"
            r"<b>Bu önermenin doğruluğunu göstermek isteyen Emir, $(x, y)$ yerine tablodakilerden hangilerini seçebilir?</b>"
        ),
        "options": [
            ("A", r"Yalnız I"),
            ("B", r"Yalnız II"),
            ("C", r"I ve II"),
            ("D", r"II ve III"),
            ("E", r"I, II ve III"),
        ],
        "answer": "C",
    },
    {
        "no": 23,
        "day": 2,
        "topic": "Bağlamsal Ortak Özellik Gösterimi (Sayfa 37)",
        "text": (
            r"Bir hava durumu bülteninde: <i>\"Bursa'da gün içi sıcaklık $-2^\circ\text{C}$ ile $13^\circ\text{C}$ arasında (sınır değerler dâhil olmamak üzere) tam sayı değerler alacaktır.\"</i> bilgisi verilmiştir.<br/>"
            r"<b>Bu sıcaklık değerlerinin oluşturduğu $S$ kümesinin ortak özellik yöntemiyle gösterimi ve eleman sayısı aşağıdakilerden hangisidir?</b>"
        ),
        "options": [
            ("A", r"$S = \{x \mid -2 \leq x \leq 13,\; x \in \mathbb{Z}\},\; s(S) = 16$"),
            ("B", r"$S = \{x \mid -2 < x < 13,\; x \in \mathbb{N}\},\; s(S) = 13$"),
            ("C", r"$S = \{x \mid -2 < x < 13,\; x \in \mathbb{Z}\},\; s(S) = 15$"),
            ("D", r"$S = \{x \mid -2 < x < 13,\; x \in \mathbb{Z}\},\; s(S) = 14$"),
            ("E", r"$S = \{x \mid -2 < x \leq 13,\; x \in \mathbb{Z}\},\; s(S) = 15$"),
        ],
        "options_vertical": True,
        "answer": "D",
    },
    {
        "no": 24,
        "day": 2,
        "topic": "Doğal Sayı Koşulu Tuzağı ve Elemanlık (Sayfa 39 / Örnek 12)",
        "text": (
            r"$A = \{x \mid -9 < x < 15,\; x = 3k,\; k \in \mathbb{N}\}$<br/>"
            r"kümesi tanımlanıyor. Buna göre aşağıdaki ifadelerden kaç tanesi <b>doğrudur</b>?<br/>"
            r"I. $-6 \in A$ &nbsp;&nbsp;&nbsp; II. $0 \in A$ &nbsp;&nbsp;&nbsp; III. $15 \notin A$<br/>"
            r"IV. $s(A) = 5$ &nbsp;&nbsp;&nbsp; V. $9 \in A$"
        ),
        "options": [
            ("A", r"$1$"),
            ("B", r"$2$"),
            ("C", r"$3$"),
            ("D", r"$4$"),
            ("E", r"$5$"),
        ],
        "answer": "D",
    },
    {
        "no": 25,
        "day": 2,
        "topic": "Sayı Kümeleri Doğru / Yanlış Değerlendirmesi (Sayfa 38)",
        "text": (
            r"Aşağıdaki ifadelerden kaç tanesi <b>kesinlikle doğrudur</b>?<br/>"
            r"• $\sqrt{36} \in \mathbb{N}$<br/>"
            r"• $2{,}\overline{7} \in \mathbb{Q}'$<br/>"
            r"• $-4 \in \mathbb{Q}$<br/>"
            r"• $\mathbb{Z} \not\subset \mathbb{N}$<br/>"
            r"• $0 \in \mathbb{Z}^+$"
        ),
        "options": [
            ("A", r"$1$"),
            ("B", r"$2$"),
            ("C", r"$3$"),
            ("D", r"$4$"),
            ("E", r"$5$"),
        ],
        "answer": "C",
    },
    {
        "no": 26,
        "day": 2,
        "topic": "Geniş Aralıkta Kesişim Eleman Sayısı (Sayfa 40 / Örnek 18-19)",
        "text": (
            r"$A = \{x \mid -60 \leq x < 150,\; x = 3k,\; k \in \mathbb{Z}\}$<br/>"
            r"$B = \{x \mid 20 < x \leq 200,\; x = 4k,\; k \in \mathbb{Z}\}$<br/>"
            r"kümeleri veriliyor. <b>Buna göre $s(A \cap B)$ değeri kaçtır?</b>"
        ),
        "options": [
            ("A", r"$10$"),
            ("B", r"$11$"),
            ("C", r"$12$"),
            ("D", r"$13$"),
            ("E", r"$14$"),
        ],
        "answer": "B",
    },
    {
        "no": 27,
        "day": 2,
        "topic": "Evrensel Kümede Tümleyen (Apartman Modeli — Sayfa 40)",
        "text": (
            r"Bir sitede $1$'den $36$'ya kadar numaralandırılmış daireler bulunmaktadır. Satışı yapılan dairelerin numaraları $A = \{1, 2, 3, 4, 5, 6, 7, 8, 9\}$ kümesini oluşturmaktadır.<br/>"
            r"<b>Buna göre satılmamış dairelerin oluşturduğu $A'$ kümesinin ortak özellik yöntemiyle gösterimi aşağıdakilerden hangisidir?</b>"
        ),
        "options": [
            ("A", r"$\{x \mid 9 < x \leq 36,\; x \in \mathbb{N}\}$"),
            ("B", r"$\{x \mid 9 \leq x \leq 36,\; x \in \mathbb{N}\}$"),
            ("C", r"$\{x \mid 9 < x < 36,\; x \in \mathbb{N}\}$"),
            ("D", r"$\{x \mid 10 < x \leq 36,\; x \in \mathbb{Z}\}$"),
            ("E", r"$\{x \mid 9 < x \leq 36,\; x \in \mathbb{R}\}$"),
        ],
        "options_vertical": True,
        "answer": "A",
    },
    {
        "no": 28,
        "day": 2,
        "topic": "Üslü ve Köklü Elemanlı Küme Farkı",
        "text": (
            r"$K = \{x \mid \sqrt{17} < x < 3^3,\; x = 5k,\; k \in \mathbb{N}\}$<br/>"
            r"$L = \{x \mid 2^3 \leq x \leq \sqrt{400},\; x = 2k,\; k \in \mathbb{N}\}$<br/>"
            r"kümeleri veriliyor. <b>Buna göre $K \setminus L$ kümesinin elemanları toplamı kaçtır?</b>"
        ),
        "options": [
            ("A", r"$20$"),
            ("B", r"$25$"),
            ("C", r"$30$"),
            ("D", r"$40$"),
            ("E", r"$45$"),
        ],
        "answer": "E",
    },
    {
        "no": 29,
        "day": 2,
        "topic": "Dikdörtgen Ekleme ile Alanı Tam Sayı Yapma (Sayfa 35 / Soru 2)",
        "diagram": "rect_add_tiles",
        "text": (
            r"Şekilde birer kenarı $6 - 3\sqrt{2}$ birim olan mavi dikdörtgenin yanına genişliği $\sqrt{2}$ birim olan özdeş turuncu dikdörtgenlerden $m$ tane eklendiğinde oluşan büyük dikdörtgenin alanı bir <b>tam sayı</b> olmaktadır.<br/>"
            r"<b>Mavi dikdörtgenin diğer kenarı $6 - 2\sqrt{2}$ birim olduğuna göre $m$ kaçtır?</b>"
        ),
        "options": [
            ("A", r"$2$"),
            ("B", r"$3$"),
            ("C", r"$4$"),
            ("D", r"$5$"),
            ("E", r"$6$"),
        ],
        "answer": "D",
    },
    {
        "no": 30,
        "day": 2,
        "topic": "Özel Ölçü Birimli Özdeş Cetveller — Alfa/Beta (Sayfa 36 / Soru 5)",
        "diagram": "rulers_alfa_beta",
        "text": (
            r"Marangoz Kerem Bey özdeş iki tahtadan birini $5$ eş parçaya bölüp birimini <b>alfa</b>, diğerini $10$ eş parçaya bölüp birimini <b>beta</b> olarak işaretlemiştir. Turuncu cetvelde $2$ bölme $\sqrt{20}$ alfa, mavi cetvelde $4$ bölme $\sqrt{128}$ beta olarak gösterilmiştir.<br/>"
            r"<b>Turuncu cetvelde tam $3$ bölme uzunluğundaki bir kalemin uzunluğu kaç betadır?</b>"
        ),
        "options": [
            ("A", r"$6\sqrt{2}$"),
            ("B", r"$8\sqrt{2}$"),
            ("C", r"$9\sqrt{2}$"),
            ("D", r"$10\sqrt{2}$"),
            ("E", r"$12\sqrt{2}$"),
        ],
        "answer": "E",
    },

    # =========================================================================
    # TEST 3 (21 ARALIK 2026 PAZARTESİ) — SORULAR 31 - 45
    # =========================================================================
    {
        "no": 31,
        "day": 3,
        "topic": "Üslü İfadelerde Sıralama (Üs Eşitleme)",
        "text": (
            r"$a = 2^{60},\quad b = 3^{45},\quad c = 5^{30}$<br/>"
            r"<b>sayılarının küçükten büyüğe doğru sıralanışı aşağıdakilerden hangisidir?</b>"
        ),
        "options": [
            ("A", r"$a < b < c$"),
            ("B", r"$a < c < b$"),
            ("C", r"$c < a < b$"),
            ("D", r"$b < a < c$"),
            ("E", r"$c < b < a$"),
        ],
        "answer": "B",
    },
    {
        "no": 32,
        "day": 3,
        "topic": "Üslü İfadelerde Kesirli Sadeleştirme",
        "text": (
            r"$$\dfrac{6^{10} + 6^{10} + 6^{10}}{3^9 \cdot 2^{11}}$$"
            r"<b>işleminin sonucu kaçtır?</b>"
        ),
        "options": [
            ("A", r"$\dfrac{3}{2}$"),
            ("B", r"$2$"),
            ("C", r"$3$"),
            ("D", r"$4$"),
            ("E", r"$\dfrac{9}{2}$"),
        ],
        "answer": "E",
    },
    {
        "no": 33,
        "day": 3,
        "topic": "Üslü İfadelerde Aralık Tahmini ve Küme",
        "text": (
            r"$M = \{n \in \mathbb{Z} \mid 30 < 2^n < 1000\}$<br/>"
            r"<b>kümesinin elemanları toplamı kaçtır?</b>"
        ),
        "options": [
            ("A", r"$35$"),
            ("B", r"$38$"),
            ("C", r"$40$"),
            ("D", r"$42$"),
            ("E", r"$45$"),
        ],
        "answer": "A",
    },
    {
        "no": 34,
        "day": 3,
        "topic": "İç İçe Kökler (Sayfa 32 / Örnek 43)",
        "text": (
            r"$$\sqrt{2 \cdot \sqrt[3]{4 \cdot \sqrt{8}}}$$"
            r"<b>ifadesinin üslü ifade biçimindeki eşiti aşağıdakilerden hangisidir?</b>"
        ),
        "options": [
            ("A", r"$2^{\frac{5}{6}}$"),
            ("B", r"$2^{\frac{7}{6}}$"),
            ("C", r"$2^{\frac{11}{12}}$"),
            ("D", r"$2^{\frac{13}{12}}$"),
            ("E", r"$2^{\frac{5}{4}}$"),
        ],
        "answer": "D",
    },
    {
        "no": 35,
        "day": 3,
        "topic": "İç İçe Köklerde Sadeleştirme (Sayfa 32 / Örnek 44)",
        "text": (
            r"$a$ pozitif bir gerçek sayı olmak üzere,<br/>"
            r"$$\dfrac{\sqrt[3]{a^2} \cdot \sqrt{a}}{\sqrt[6]{a^5}}$$"
            r"<b>işleminin sonucu aşağıdakilerden hangisidir?</b>"
        ),
        "options": [
            ("A", r"$\sqrt[3]{a}$"),
            ("B", r"$\sqrt{a}$"),
            ("C", r"$a$"),
            ("D", r"$a\sqrt[3]{a}$"),
            ("E", r"$a^2$"),
        ],
        "answer": "A",
    },
    {
        "no": 36,
        "day": 3,
        "topic": "Köklü Kesme ve Ücret Problemi (Sayfa 32 / Örnek 45)",
        "text": (
            r"Bir marangoz $\sqrt{588}\text{ cm}$ uzunluğundaki ahşap çıtayı her birinin uzunluğu $2\sqrt{3}\text{ cm}$ olan eş parçalara ayıracaktır. Marangoz her bir kesim işlemi için $15\text{ TL}$ ücret almaktadır.<br/>"
            r"<b>Buna göre bu parçalama işlemi için toplam kaç TL ücret alınır?</b>"
        ),
        "options": [
            ("A", r"$75$"),
            ("B", r"$90$"),
            ("C", r"$105$"),
            ("D", r"$120$"),
            ("E", r"$135$"),
        ],
        "answer": "B",
    },
    {
        "no": 37,
        "day": 3,
        "topic": "Eşlenik Paydalı Toplama ve Kare Alma (Sayfa 34)",
        "text": (
            r"$$\left(\dfrac{4}{\sqrt{6} - \sqrt{2}} - \dfrac{4}{\sqrt{6} + \sqrt{2}}\right)^2$$"
            r"<b>işleminin sonucu kaçtır?</b>"
        ),
        "options": [
            ("A", r"$2$"),
            ("B", r"$4$"),
            ("C", r"$5$"),
            ("D", r"$6$"),
            ("E", r"$8$"),
        ],
        "answer": "E",
    },
    {
        "no": 38,
        "day": 3,
        "topic": "Rakam, Doğal, Tam ve Rasyonel Sayı Tablosu (Sayfa 38)",
        "text": (
            r"Aşağıdaki sayılardan hangisi hem $\mathbb{Z}$ (tam sayılar) kümesinin <b>elemanı değil</b> hem de $\mathbb{Q}'$ (irrasyonel sayılar) kümesinin <b>elemanı değildir</b>?"
        ),
        "options": [
            ("A", r"$-\sqrt{49}$"),
            ("B", r"$\sqrt[3]{27}$"),
            ("C", r"$\sqrt{12}$"),
            ("D", r"$\pi + 1$"),
            ("E", r"$0{,}\overline{6}$"),
        ],
        "answer": "E",
    },
    {
        "no": 39,
        "day": 3,
        "topic": "Kümelerde Birleşim Eleman Sayısı (Sayfa 40 / Örnek 21)",
        "text": (
            r"$A = \{x \mid 1 \leq x \leq 60,\; x = 4k,\; k \in \mathbb{N}\}$<br/>"
            r"$B = \{x \mid 1 \leq x \leq 60,\; x = 6k,\; k \in \mathbb{N}\}$<br/>"
            r"kümeleri veriliyor. <b>Buna göre $s(A \cup B)$ kaçtır?</b>"
        ),
        "options": [
            ("A", r"$18$"),
            ("B", r"$19$"),
            ("C", r"$20$"),
            ("D", r"$21$"),
            ("E", r"$25$"),
        ],
        "answer": "C",
    },
    {
        "no": 40,
        "day": 3,
        "topic": "Kümelerde Fark Eleman Sayısı — Negatif Sınırlı (Sayfa 40 / Örnek 22-23)",
        "text": (
            r"$A = \{x \mid -40 \leq x \leq 80,\; x = 5k,\; k \in \mathbb{Z}\}$<br/>"
            r"$B = \{x \mid 0 < x \leq 100,\; x = 10k,\; k \in \mathbb{Z}\}$<br/>"
            r"kümeleri veriliyor. <b>Buna göre $s(A \setminus B)$ kaçtır?</b>"
        ),
        "options": [
            ("A", r"$15$"),
            ("B", r"$16$"),
            ("C", r"$17$"),
            ("D", r"$18$"),
            ("E", r"$19$"),
        ],
        "answer": "C",
    },
    {
        "no": 41,
        "day": 3,
        "topic": "Kutu İçi İşlemle Tam Sayı Kümesi (Sayfa 38 / Örnek 8)",
        "text": (
            r"$(-6) \;\square\; 4 \in \mathbb{Z}^-$<br/>"
            r"ifadesinin doğru olabilmesi için $\square$ yerine $+$, $-$, $\cdot$ ve $:$ işlemlerinden <b>kaç tanesi yazılabilir?</b>"
        ),
        "options": [
            ("A", r"$0$"),
            ("B", r"$1$"),
            ("C", r"$2$"),
            ("D", r"$3$"),
            ("E", r"$4$"),
        ],
        "answer": "D",
    },
    {
        "no": 42,
        "day": 3,
        "topic": "Alt Küme İlişkileri (Sayfa 39 / Örnek 10)",
        "text": (
            r"$A = \{0, 2, 4, 6\}$ ve $B = \{\sqrt{4}, \sqrt{16}, 2^0, 2^3\}$ kümeleri veriliyor.<br/>"
            r"Buna göre aşağıdakilerden hangisi <b>doğrudur</b>?"
        ),
        "options": [
            ("A", r"$A \subset B$"),
            ("B", r"$B \subset A$"),
            ("C", r"$A \cap B = \{2, 4\}$"),
            ("D", r"$s(A \cup B) = 7$"),
            ("E", r"$s(B \setminus A) = 1$"),
        ],
        "answer": "C",
    },
    {
        "no": 43,
        "day": 3,
        "topic": "İki Aşamalı Ortak Özellik Kümesi (Sayfa 37 / Örnek 5)",
        "text": (
            r"$A = \{x \mid -3 \leq x < 3,\; x \in \mathbb{Z}\}$<br/>"
            r"$B = \{x^2 + 1 \mid x \in A\}$<br/>"
            r"kümeleri veriliyor. <b>Buna göre $s(B)$ ile $B$'nin elemanları toplamının toplamı kaçtır?</b>"
        ),
        "options": [
            ("A", r"$22$"),
            ("B", r"$23$"),
            ("C", r"$24$"),
            ("D", r"$26$"),
            ("E", r"$28$"),
        ],
        "answer": "A",
    },
    {
        "no": 44,
        "day": 3,
        "topic": "Eşit Basamaklı Merdiven ve Köklü Boy Problemi (Sayfa 31 / Örnek 38)",
        "diagram": "stairs_height",
        "text": (
            r"Eş yükseklikte $4$ basamaktan oluşan ve toplam yüksekliği $\sqrt{128}\text{ birim}$ olan merdivende, "
            r"Deniz $3$. basamakta, Ece $1$. basamakta durduğunda başlarının üst hizası eşit olmaktadır.<br/>"
            r"<b>Deniz ile Ece'nin boyları toplamı $\sqrt{512}\text{ birim}$ olduğuna göre, Deniz'in boyu kaç birimdir?</b>"
        ),
        "options": [
            ("A", r"$5\sqrt{2}$"),
            ("B", r"$6\sqrt{2}$"),
            ("C", r"$7\sqrt{2}$"),
            ("D", r"$8\sqrt{2}$"),
            ("E", r"$10\sqrt{2}$"),
        ],
        "answer": "B",
    },
    {
        "no": 45,
        "day": 3,
        "topic": "Karesel Arsada İki Kare Bölüm ve Çevre (Sayfa 35 / Soru 4)",
        "diagram": "arsa_192",
        "text": (
            r"Alanı $192\text{ m}^2$ olan kare şeklindeki bir parkın planında ② ve ③ numaralı bölümler birbirine eş <b>kareler</b> olarak tasarlanmıştır.<br/>"
            r"<b>Buna göre üstte kalan ① numaralı dikdörtgen bölümün çevresi kaç metredir?</b>"
        ),
        "options": [
            ("A", r"$16\sqrt{3}$"),
            ("B", r"$20\sqrt{3}$"),
            ("C", r"$22\sqrt{3}$"),
            ("D", r"$24\sqrt{3}$"),
            ("E", r"$28\sqrt{3}$"),
        ],
        "answer": "D",
    },

    # =========================================================================
    # TEST 4 (22 ARALIK 2026 SALI) — SORULAR 46 - 60
    # =========================================================================
    {
        "no": 46,
        "day": 4,
        "topic": "Üslü İfadelerde Bölme ve Negatif Kuvvet",
        "text": (
            r"$$\dfrac{0{,}004 \cdot 10^8 + 2{,}6 \cdot 10^5}{1{,}1 \cdot 10^4}$$"
            r"<b>işleminin sonucu kaçtır?</b>"
        ),
        "options": [
            ("A", r"$60$"),
            ("B", r"$55$"),
            ("C", r"$50$"),
            ("D", r"$45$"),
            ("E", r"$40$"),
        ],
        "answer": "A",
    },
    {
        "no": 47,
        "day": 4,
        "topic": "Üslü Denklem — Tabanların Eşitlenmesi",
        "text": (
            r"$\left(\dfrac{4}{9}\right)^{2x - 1} = \left(\dfrac{27}{8}\right)^{x + 4}$<br/>"
            r"<b>denklemini sağlayan $x$ gerçek sayısı kaçtır?</b>"
        ),
        "options": [
            ("A", r"$-3$"),
            ("B", r"$-2$"),
            ("C", r"$-\dfrac{10}{7}$"),
            ("D", r"$-\dfrac{8}{7}$"),
            ("E", r"$\dfrac{10}{7}$"),
        ],
        "answer": "C",
    },
    {
        "no": 48,
        "day": 4,
        "topic": "Üslü İfadeler — Yarılanma Bağlam Sorusu",
        "text": (
            r"Bir laboratuvardaki radyoaktif maddenin kütlesi her $6$ saatte bir yarıya düşmektedir. Başlangıç kütlesi $64^2\text{ mg}$ olan bu maddenin <b>$48$ saat sonra kalan kütlesi kaç mg olur?</b>"
        ),
        "options": [
            ("A", r"$2$"),
            ("B", r"$4$"),
            ("C", r"$8$"),
            ("D", r"$12$"),
            ("E", r"$16$"),
        ],
        "answer": "E",
    },
    {
        "no": 49,
        "day": 4,
        "topic": "Köklü İfadelerde Çarpma-Bölme (Sayfa 31 / Örnek 40)",
        "text": (
            r"$$\dfrac{\sqrt{32} \cdot \sqrt{45}}{\sqrt{40}}$$"
            r"<b>işleminin sonucu kaçtır?</b>"
        ),
        "options": [
            ("A", r"$4$"),
            ("B", r"$5$"),
            ("C", r"$6$"),
            ("D", r"$8$"),
            ("E", r"$9$"),
        ],
        "answer": "C",
    },
    {
        "no": 50,
        "day": 4,
        "topic": "Üslü-Köklü Kesir Sadeleştirme (Sayfa 31 / Örnek 41)",
        "text": (
            r"$$\dfrac{3^{\frac{1}{2}} \cdot 5^{\frac{1}{3}}}{15^{\frac{1}{6}}}$$"
            r"<b>işleminin sonucu aşağıdakilerden hangisidir?</b>"
        ),
        "options": [
            ("A", r"$\sqrt[6]{15}$"),
            ("B", r"$\sqrt[6]{45}$"),
            ("C", r"$\sqrt[6]{75}$"),
            ("D", r"$\sqrt[3]{15}$"),
            ("E", r"$\sqrt{15}$"),
        ],
        "answer": "B",
    },
    {
        "no": 51,
        "day": 4,
        "topic": "Eşlenik ile Payda Eşitleme (Sayfa 34 / Örnek 52-53)",
        "text": (
            r"$$\dfrac{3}{2 - \sqrt{7}} + \dfrac{3}{2 + \sqrt{7}}$$"
            r"<b>işleminin sonucu kaçtır?</b>"
        ),
        "options": [
            ("A", r"$-4$"),
            ("B", r"$-2$"),
            ("C", r"$2$"),
            ("D", r"$4$"),
            ("E", r"$2\sqrt{7}$"),
        ],
        "answer": "A",
    },
    {
        "no": 52,
        "day": 4,
        "topic": "Üslü Kuvvetli Eşlenik İşlemi (Sayfa 34 / Örnek 56)",
        "text": (
            r"$(\sqrt{10} - 3)^{15} \cdot (\sqrt{10} + 3)^{16} - \sqrt{10}$<br/>"
            r"<b>işleminin sonucu kaçtır?</b>"
        ),
        "options": [
            ("A", r"$-3$"),
            ("B", r"$1$"),
            ("C", r"$2$"),
            ("D", r"$3$"),
            ("E", r"$6$"),
        ],
        "answer": "D",
    },
    {
        "no": 53,
        "day": 4,
        "topic": "Sayı Kümeleri — Liste ve Ortak Özellik Eşleştirme (Sayfa 37)",
        "text": (
            r"$P = \{11, 15, 19, 23, 27, 31\}$<br/>"
            r"<b>kümesinin ortak özellik yöntemiyle gösterimi aşağıdakilerden hangisidir?</b>"
        ),
        "options": [
            ("A", r"$\{x \mid 10 < x < 32,\; x = 4k + 1,\; k \in \mathbb{N}\}$"),
            ("B", r"$\{x \mid 10 < x < 32,\; x = 4k + 3,\; k \in \mathbb{N}\}$"),
            ("C", r"$\{x \mid 11 \leq x \leq 31,\; x = 4k - 3,\; k \in \mathbb{N}\}$"),
            ("D", r"$\{x \mid 11 < x < 31,\; x = 4k + 3,\; k \in \mathbb{Z}\}$"),
            ("E", r"$\{x \mid 10 \leq x \leq 32,\; x = 3k + 2,\; k \in \mathbb{N}\}$"),
        ],
        "options_vertical": True,
        "answer": "B",
    },
    {
        "no": 54,
        "day": 4,
        "topic": "Sayı Kümeleri Arasındaki İlişkiler (Sayfa 38-39)",
        "text": (
            r"Aşağıdaki ifadelerden hangisi <b>doğrudur</b>?"
        ),
        "options": [
            ("A", r"$\mathbb{Z} \subset \mathbb{N}$"),
            ("B", r"$\mathbb{Q}' \subset \mathbb{Q}$"),
            ("C", r"$\sqrt[3]{-27} \in \mathbb{N}$"),
            ("D", r"$-\dfrac{12}{4} \in \mathbb{Z}^-$"),
            ("E", r"$1{,}\overline{9} \in \mathbb{Q}'$"),
        ],
        "answer": "D",
    },
    {
        "no": 55,
        "day": 4,
        "topic": "Geniş Aralıkta Terim Sayısı ve Küme (Sayfa 37 / Örnek 6)",
        "text": (
            r"$T = \{x \mid 75 \leq x < 245,\; x = 7k,\; k \in \mathbb{N}\}$<br/>"
            r"<b>kümesinin eleman sayısı $s(T)$ kaçtır?</b>"
        ),
        "options": [
            ("A", r"$20$"),
            ("B", r"$21$"),
            ("C", r"$22$"),
            ("D", r"$23$"),
            ("E", r"$24$"),
        ],
        "answer": "E",
    },
    {
        "no": 56,
        "day": 4,
        "topic": "Kesişim Kümesinin Ortak Özellik Gösterimi (Sayfa 40 / Örnek 18)",
        "text": (
            r"$A = \{x \mid -12 < x \leq 60,\; x = 2k,\; k \in \mathbb{Z}\}$<br/>"
            r"$B = \{x \mid 6 \leq x < 90,\; x = 5k,\; k \in \mathbb{Z}\}$<br/>"
            r"kümeleri veriliyor. <b>Buna göre $A \cap B$ kümesinin ortak özellik yöntemiyle gösterimi aşağıdakilerden hangisidir?</b>"
        ),
        "options": [
            ("A", r"$\{x \mid 6 \leq x \leq 60,\; x = 10k,\; k \in \mathbb{Z}\}$"),
            ("B", r"$\{x \mid -12 < x < 90,\; x = 10k,\; k \in \mathbb{Z}\}$"),
            ("C", r"$\{x \mid 6 < x < 60,\; x = 10k,\; k \in \mathbb{Z}\}$"),
            ("D", r"$\{x \mid 6 \leq x \leq 60,\; x = 7k,\; k \in \mathbb{Z}\}$"),
            ("E", r"$\{x \mid 10 < x \leq 60,\; x = 10k,\; k \in \mathbb{Z}\}$"),
        ],
        "options_vertical": True,
        "answer": "A",
    },
    {
        "no": 57,
        "day": 4,
        "topic": "Venn Şeması ile Sayı Kümeleri Eleman Yerleştirme (Sayfa 38-39)",
        "diagram": "venn_number_sets",
        "text": (
            r"Yukarıdaki sayı kümeleri şemasında taralı bölgede bulunan elemanlar $\mathbb{Q} \setminus \mathbb{Z}$ kümesine aittir.<br/>"
            r"<b>Buna göre aşağıdaki sayılardan hangisi taralı bölgede yer alır?</b>"
        ),
        "options": [
            ("A", r"$-\sqrt{81}$"),
            ("B", r"$2^0 + 3^1$"),
            ("C", r"$\sqrt{10}$"),
            ("D", r"$5^{-2}$"),
            ("E", r"$\sqrt[3]{-64}$"),
        ],
        "answer": "D",
    },
    {
        "no": 58,
        "day": 4,
        "topic": "Kümelerde Tümleyen ve Kesişim (Sayfa 40 / Örnek 16)",
        "text": (
            r"$E = \{x \mid 1 \leq x \leq 20,\; x \in \mathbb{N}\}$ evrensel kümesinin alt kümeleri,<br/>"
            r"$A = \{x \mid x = 2k,\; k \in \mathbb{Z}^+\}$ ve $B = \{x \mid x = 3k,\; k \in \mathbb{Z}^+\}$ olarak veriliyor.<br/>"
            r"<b>Buna göre $s(A \cap B')$ değeri kaçtır?</b>"
        ),
        "options": [
            ("A", r"$5$"),
            ("B", r"$6$"),
            ("C", r"$7$"),
            ("D", r"$8$"),
            ("E", r"$10$"),
        ],
        "answer": "C",
    },
    {
        "no": 59,
        "day": 4,
        "topic": "Tahterevalli Denge Problemi — Köklü (Sayfa 30 / Örnek 35)",
        "diagram": "seesaw_root",
        "text": (
            r"Destek noktası tahtanın tam orta noktası olan şekildeki tahterevallide Ali yerden $\sqrt{243}\text{ birim}$, Mert ise yerden $\sqrt{27}\text{ birim}$ yüksekliktedir.<br/>"
            r"<b>Buna göre Mert kaç birim yukarı hareket ederse tahterevalli zemine paralel konuma gelir?</b>"
        ),
        "options": [
            ("A", r"$2\sqrt{3}$"),
            ("B", r"$3\sqrt{3}$"),
            ("C", r"$4\sqrt{3}$"),
            ("D", r"$5\sqrt{3}$"),
            ("E", r"$6\sqrt{3}$"),
        ],
        "answer": "B",
    },
    {
        "no": 60,
        "day": 4,
        "topic": "İki Cetvelle Çubuk Ölçümü ve Uç Konumu (Sayfa 36 / Soru 6)",
        "diagram": "rod_measure_rulers",
        "text": (
            r"Özdeş iki tahtadan turuncu cetvel $4$ eş bölmeye (birim: kema, $2$ bölme $= \sqrt{32}$ kema), "
            r"mavi cetvel $8$ eş bölmeye (birim: tera, $4$ bölme $= \sqrt{72}$ tera) ayrılmıştır.<br/>"
            r"<b>Uzunluğu $\sqrt{338}$ kema olan bir çubuk uç uca eklenen mavi cetvellerle ölçüldüğünde çubuğun ucu kaçıncı mavi cetvelin hangi çizgisine denk gelir?</b>"
        ),
        "options": [
            ("A", r"$1$. mavi cetvelin $6$. bölme çizgisine"),
            ("B", r"$1$. mavi cetvelin sonuna"),
            ("C", r"$2$. mavi cetvelin $3$. bölme çizgisine"),
            ("D", r"$2$. mavi cetvelin $4$. bölme çizgisine"),
            ("E", r"$2$. mavi cetvelin $5$. bölme çizgisine"),
        ],
        "options_vertical": True,
        "answer": "E",
    },

    # =========================================================================
    # TEST 5 (23 ARALIK 2026 ÇARŞAMBA) — SORULAR 61 - 75
    # =========================================================================
    {
        "no": 61,
        "day": 5,
        "topic": "Üslü İfadelerde Ortak Parantez ve Sadeleştirme",
        "text": (
            r"$$\dfrac{4^9 + 4^8 + 4^7}{2^{16} - 2^{14}}$$"
            r"<b>işleminin sonucu kaçtır?</b>"
        ),
        "options": [
            ("A", r"$5$"),
            ("B", r"$6$"),
            ("C", r"$7$"),
            ("D", r"$8$"),
            ("E", r"$9$"),
        ],
        "answer": "C",
    },
    {
        "no": 62,
        "day": 5,
        "topic": "Tekrarlı Toplama ve Çarpma — Üslü Denklem",
        "text": (
            r"$A = \underbrace{3^n + 3^n + \dots + 3^n}_{9\text{ tane}}$ ve "
            r"$B = 3^n \cdot 3^n \cdot 3^n$ olarak veriliyor.<br/>"
            r"<b>$\dfrac{A}{B} = \dfrac{1}{81}$ olduğuna göre $n$ kaçtır?</b>"
        ),
        "options": [
            ("A", r"$2$"),
            ("B", r"$3$"),
            ("C", r"$4$"),
            ("D", r"$5$"),
            ("E", r"$6$"),
        ],
        "answer": "B",
    },
    {
        "no": 63,
        "day": 5,
        "topic": "Negatif Üslü İfadelerde Sıralama",
        "text": (
            r"$x = \left(\dfrac{1}{2}\right)^{18},\quad y = \left(\dfrac{1}{3}\right)^{12},\quad z = \left(\dfrac{1}{5}\right)^6$<br/>"
            r"<b>sayılarının küçükten büyüğe doğru sıralanışı aşağıdakilerden hangisidir?</b>"
        ),
        "options": [
            ("A", r"$y < x < z$"),
            ("B", r"$x < y < z$"),
            ("C", r"$z < x < y$"),
            ("D", r"$y < z < x$"),
            ("E", r"$z < y < x$"),
        ],
        "answer": "A",
    },
    {
        "no": 64,
        "day": 5,
        "topic": "Köklü İfadelerde Ortak Parantez ve Payda Rasyonelleştirme (Sayfa 34)",
        "text": (
            r"$$\dfrac{\sqrt{15} + \sqrt{5}}{\sqrt{3} + 1} + \dfrac{15}{\sqrt{5}} - \sqrt{20}$$"
            r"<b>işleminin sonucu aşağıdakilerden hangisidir?</b>"
        ),
        "options": [
            ("A", r"$0$"),
            ("B", r"$\sqrt{5}$"),
            ("C", r"$2\sqrt{5}$"),
            ("D", r"$3\sqrt{5}$"),
            ("E", r"$4\sqrt{5}$"),
        ],
        "answer": "C",
    },
    {
        "no": 65,
        "day": 5,
        "topic": "İç İçe Eşlenik Kök Çarpımı (Sayfa 34 / Örnek 55)",
        "text": (
            r"$\sqrt{6 - \sqrt{11}} \cdot \sqrt{6 + \sqrt{11}} + \sqrt{3 - \sqrt{5}} \cdot \sqrt{3 + \sqrt{5}}$<br/>"
            r"<b>işleminin sonucu kaçtır?</b>"
        ),
        "options": [
            ("A", r"$4$"),
            ("B", r"$5$"),
            ("C", r"$6$"),
            ("D", r"$7$"),
            ("E", r"$8$"),
        ],
        "answer": "D",
    },
    {
        "no": 66,
        "day": 5,
        "topic": "Küpköklerde Toplama ve Çıkarma (Sayfa 30 / Örnek 33)",
        "text": (
            r"$\sqrt[3]{250} + \sqrt[3]{16} - \sqrt[3]{54}$<br/>"
            r"<b>işleminin sonucu aşağıdakilerden hangisidir?</b>"
        ),
        "options": [
            ("A", r"$0$"),
            ("B", r"$\sqrt[3]{2}$"),
            ("C", r"$2\sqrt[3]{2}$"),
            ("D", r"$3\sqrt[3]{2}$"),
            ("E", r"$4\sqrt[3]{2}$"),
        ],
        "answer": "E",
    },
    {
        "no": 67,
        "day": 5,
        "topic": "Köklü Çarpımı Tam Sayı Yapan Değerlerin Toplamı (Sayfa 35)",
        "text": (
            r"$A$ pozitif bir tam sayı olmak üzere, $\sqrt{80} \cdot \sqrt{A}$ çarpımının sonucu bir tam sayıdır.<br/>"
            r"<b>$A < 100$ olduğuna göre, $A$'nın alabileceği farklı değerlerin toplamı kaçtır?</b>"
        ),
        "options": [
            ("A", r"$150$"),
            ("B", r"$155$"),
            ("C", r"$160$"),
            ("D", r"$165$"),
            ("E", r"$175$"),
        ],
        "answer": "A",
    },
    {
        "no": 68,
        "day": 5,
        "topic": "Ortak Özellik Yöntemi ve Terim Sayısı (Sayfa 37 / Örnek 6)",
        "text": (
            r"$A = \{x \mid 120 \leq x \leq 300,\; x = 12k,\; k \in \mathbb{N}\}$<br/>"
            r"<b>kümesinin eleman sayısı $s(A)$ kaçtır?</b>"
        ),
        "options": [
            ("A", r"$13$"),
            ("B", r"$14$"),
            ("C", r"$15$"),
            ("D", r"$16$"),
            ("E", r"$17$"),
        ],
        "answer": "D",
    },
    {
        "no": 69,
        "day": 5,
        "topic": r"İrrasyonel Sayılar ($\mathbb{Q}'$) Ayırt Etme (Sayfa 38)",
        "text": (
            r"Aşağıdaki sayılardan kaç tanesi <b>irrasyonel sayılar ($\mathbb{Q}'$)</b> kümesinin elemanıdır?<br/>"
            r"$0{,}\overline{3}$, &nbsp; $\sqrt{0{,}49}$, &nbsp; $\sqrt{0{,}9}$, &nbsp; $\sqrt[3]{-64}$,<br/>"
            r"$\dfrac{\sqrt{18}}{\sqrt{2}}$, &nbsp; $\pi - 2$, &nbsp; $\sqrt{2} + 3$"
        ),
        "options": [
            ("A", r"$2$"),
            ("B", r"$3$"),
            ("C", r"$4$"),
            ("D", r"$5$"),
            ("E", r"$6$"),
        ],
        "answer": "B",
    },
    {
        "no": 70,
        "day": 5,
        "topic": "Tam Sayı Katsayılı Kümede Elemanlık ve Alt Küme (Sayfa 39)",
        "text": (
            r"$A = \{x \mid -10 \leq x < 14,\; x = 4k,\; k \in \mathbb{Z}\}$<br/>"
            r"kümesi tanımlanıyor. Buna göre aşağıdakilerden hangisi <b>yanlıştır</b>?"
        ),
        "options": [
            ("A", r"$-8 \in A$"),
            ("B", r"$0 \in A$"),
            ("C", r"$-10 \notin A$"),
            ("D", r"$s(A) = 6$"),
            ("E", r"$A \subset \mathbb{N}$"),
        ],
        "answer": "E",
    },
    {
        "no": 71,
        "day": 5,
        "topic": "İki Kümenin Birleşiminin Eleman Sayısı (Sayfa 40 / Örnek 21)",
        "text": (
            r"$A = \{x \mid 10 < x \leq 90,\; x = 5k,\; k \in \mathbb{N}\}$<br/>"
            r"$B = \{x \mid 10 < x \leq 90,\; x = 3k,\; k \in \mathbb{N}\}$<br/>"
            r"kümeleri veriliyor. <b>Buna göre $s(A \cup B)$ kaçtır?</b>"
        ),
        "options": [
            ("A", r"$35$"),
            ("B", r"$36$"),
            ("C", r"$37$"),
            ("D", r"$38$"),
            ("E", r"$43$"),
        ],
        "answer": "C",
    },
    {
        "no": 72,
        "day": 5,
        "topic": "Fark Kümesinin Elemanları Toplamı (Sayfa 40 / Örnek 15)",
        "text": (
            r"$A = \{x \mid 3 < x < 20,\; x = 2k,\; k \in \mathbb{N}\}$<br/>"
            r"$B = \{x \mid 6 \leq x \leq 24,\; x = 3k,\; k \in \mathbb{N}\}$<br/>"
            r"kümeleri veriliyor. <b>Buna göre $B - A$ kümesinin elemanları toplamı kaçtır?</b>"
        ),
        "options": [
            ("A", r"$54$"),
            ("B", r"$60$"),
            ("C", r"$63$"),
            ("D", r"$69$"),
            ("E", r"$75$"),
        ],
        "answer": "D",
    },
    {
        "no": 73,
        "day": 5,
        "topic": "Köklü Sınırlı Tam Sayı Kümesi ve Kesişim",
        "text": (
            r"$A = \{x \mid -\sqrt{10} < x < \sqrt{50},\; x \in \mathbb{Z}\}$<br/>"
            r"$B = \{x \mid x = 2k + 1,\; k \in \mathbb{Z}\}$<br/>"
            r"kümeleri veriliyor. <b>Buna göre $s(A \cap B)$ değeri kaçtır?</b>"
        ),
        "options": [
            ("A", r"$5$"),
            ("B", r"$6$"),
            ("C", r"$7$"),
            ("D", r"$8$"),
            ("E", r"$9$"),
        ],
        "answer": "B",
    },
    {
        "no": 74,
        "day": 5,
        "topic": "Kare Halı Üzerindeki Motifler ve Çevre (Sayfa 30 / Örnek 37)",
        "diagram": "carpet_squares",
        "text": (
            r"Gri renkli kare halının yüzeyine, birer köşeleri birbirine değecek biçimde alanları $98\text{ cm}^2$, $32\text{ cm}^2$ ve $8\text{ cm}^2$ olan üç kare motif işlenmiştir.<br/>"
            r"<b>Buna göre gri renkli halının çevresi kaç cm'dir?</b>"
        ),
        "options": [
            ("A", r"$52\sqrt{2}$"),
            ("B", r"$54\sqrt{2}$"),
            ("C", r"$56\sqrt{2}$"),
            ("D", r"$60\sqrt{2}$"),
            ("E", r"$64\sqrt{2}$"),
        ],
        "answer": "A",
    },
    {
        "no": 75,
        "day": 5,
        "topic": "Sayı Doğrusunda Menteşe ve Eşlenik Çarpımı (Sayfa 34 / Örnek 57)",
        "diagram": "hinge_8_10_h5",
        "text": (
            r"Şekilde $K$ noktası sayı doğrusunda $8$'e sabitlenmiş $[KL]$ çubuğunun $L$ ucu sayı doğrusuna $5$ birim dik uzaklıkta olup dik izdüşümü $10$ noktasındadır.<br/>"
            r"<b>$[KL]$ çubuğu $K$ etrafında sağa ve sola yatırıldığında $L$ ucuna denk gelen iki sayının çarpımı kaçtır?</b>"
        ),
        "options": [
            ("A", r"$29$"),
            ("B", r"$31$"),
            ("C", r"$33$"),
            ("D", r"$34$"),
            ("E", r"$35$"),
        ],
        "answer": "E",
    },

    # =========================================================================
    # TEST 6 (24 ARALIK 2026 PERŞEMBE) — SORULAR 76 - 90
    # =========================================================================
    {
        "no": 76,
        "day": 6,
        "topic": "Üslü İfadelerde Değer Hesaplama",
        "text": (
            r"$4^x = 3$ olduğuna göre,<br/>"
            r"<b>$8^{2x + 1} \cdot 2^{-2x}$ ifadesinin değeri kaçtır?</b>"
        ),
        "options": [
            ("A", r"$36$"),
            ("B", r"$48$"),
            ("C", r"$54$"),
            ("D", r"$72$"),
            ("E", r"$96$"),
        ],
        "answer": "D",
    },
    {
        "no": 77,
        "day": 6,
        "topic": "Çok Küçük Sayılarda Bilimsel Gösterim",
        "text": (
            r"Bir mikroorganizmanın ortalama kütlesi $4{,}5 \cdot 10^{-11}\text{ gram}$dır. Laboratuvar örneğinde bu mikroorganizmadan $8 \cdot 10^6$ adet bulunmaktadır.<br/>"
            r"<b>Buna göre toplam kütlenin miligram cinsinden bilimsel gösterimi aşağıdakilerden hangisidir?</b> ($1\text{ g} = 10^3\text{ mg}$)"
        ),
        "options": [
            ("A", r"$3{,}6 \cdot 10^{-1}$"),
            ("B", r"$3{,}6 \cdot 10^{-2}$"),
            ("C", r"$3{,}6 \cdot 10^{-3}$"),
            ("D", r"$3{,}6 \cdot 10^{-4}$"),
            ("E", r"$4{,}5 \cdot 10^{-2}$"),
        ],
        "answer": "A",
    },
    {
        "no": 78,
        "day": 6,
        "topic": "İki Bilinmeyenli Üslü Denklem Çarpımı",
        "text": (
            r"$2^a = 5$ ve $5^b = 16$ eşitlikleri veriliyor.<br/>"
            r"<b>Buna göre $3^{a \cdot b} - 2^{a \cdot b}$ işleminin sonucu kaçtır?</b>"
        ),
        "options": [
            ("A", r"$19$"),
            ("B", r"$49$"),
            ("C", r"$65$"),
            ("D", r"$73$"),
            ("E", r"$85$"),
        ],
        "answer": "C",
    },
    {
        "no": 79,
        "day": 6,
        "topic": "Çokgen İçine Yazılan Köklü Modelleme (Sayfa 32 / Örnek 46)",
        "diagram": "polygon_roots",
        "text": (
            r"$n$ kenarlı bir çokgenin içine yazılan $a$ pozitif sayısı $\sqrt[n-1]{a}$ biçiminde tanımlanmaktadır (örneğin üçgen içindeki $5$ sayısı $\sqrt[3-1]{5} = \sqrt{5}$'e eşittir).<br/>"
            r"<b>Buna göre yukarıda verilen işlemin sonucu kaçtır?</b>"
        ),
        "options": [
            ("A", r"$4$"),
            ("B", r"$5$"),
            ("C", r"$6$"),
            ("D", r"$8$"),
            ("E", r"$10$"),
        ],
        "answer": "C",
    },
    {
        "no": 80,
        "day": 6,
        "topic": "Köklü Dikdörtgenlerin Alan Farkı (Sayfa 32 / Örnek 47)",
        "diagram": "two_rects_area",
        "text": (
            r"Yukarıda kenar uzunlukları verilen yeşil dikdörtgenin alanı, turuncu dikdörtgenin alanından <b>kaç $\text{cm}^2$ fazladır?</b>"
        ),
        "options": [
            ("A", r"$4\sqrt{6}$"),
            ("B", r"$6\sqrt{6}$"),
            ("C", r"$8\sqrt{6}$"),
            ("D", r"$9\sqrt{6}$"),
            ("E", r"$12\sqrt{6}$"),
        ],
        "answer": "B",
    },
    {
        "no": 81,
        "day": 6,
        "topic": "Zincirleme Eşlenik Payda Rasyonelleştirme (Sayfa 34)",
        "text": (
            r"$$\dfrac{2}{\sqrt{5} + \sqrt{3}} + \dfrac{2}{\sqrt{7} + \sqrt{5}} + \dfrac{2}{3 + \sqrt{7}}$$"
            r"<b>işleminin sonucu aşağıdakilerden hangisidir?</b>"
        ),
        "options": [
            ("A", r"$3 - \sqrt{3}$"),
            ("B", r"$3 + \sqrt{3}$"),
            ("C", r"$\sqrt{7} - \sqrt{3}$"),
            ("D", r"$3 - \sqrt{5}$"),
            ("E", r"$2\sqrt{3}$"),
        ],
        "answer": "A",
    },
    {
        "no": 82,
        "day": 6,
        "topic": "İç İçe Kök Denklemi (Sayfa 32 / Örnek 43)",
        "text": (
            r"$\sqrt[3]{2 \cdot \sqrt{2^x}} = 4$<br/>"
            r"<b>denklemini sağlayan $x$ gerçek sayısı kaçtır?</b>"
        ),
        "options": [
            ("A", r"$6$"),
            ("B", r"$8$"),
            ("C", r"$9$"),
            ("D", r"$10$"),
            ("E", r"$12$"),
        ],
        "answer": "D",
    },
    {
        "no": 83,
        "day": 6,
        "topic": "Köklü İfadelerde Rasyonel Yapan İşlem Seçimi (Sayfa 38)",
        "text": (
            r"$\sqrt{12} \;\square\; \sqrt{3} \in \mathbb{Q}$<br/>"
            r"ifadesinin doğru olabilmesi için $\square$ yerine $+$, $-$, $\cdot$ ve $:$ işlemlerinden <b>hangileri yazılabilir?</b>"
        ),
        "options": [
            ("A", r"Yalnız $\cdot$"),
            ("B", r"Yalnız $:$"),
            ("C", r"$+$ ve $-$"),
            ("D", r"$-$, $\cdot$ ve $:$"),
            ("E", r"$\cdot$ ve $:$"),
        ],
        "answer": "E",
    },
    {
        "no": 84,
        "day": 6,
        "topic": "Kümelerde Simetrik Fark Eleman Sayısı (Sayfa 40 / Örnek 15-16)",
        "text": (
            r"$A = \{x \mid -8 < x \leq 12,\; x = 4k,\; k \in \mathbb{Z}\}$<br/>"
            r"$B = \{x \mid -6 \leq x < 10,\; x = 2k,\; k \in \mathbb{Z}\}$<br/>"
            r"kümeleri veriliyor. <b>Buna göre $s(A \cap B') + s(B \cap A')$ toplamı kaçtır?</b>"
        ),
        "options": [
            ("A", r"$4$"),
            ("B", r"$5$"),
            ("C", r"$6$"),
            ("D", r"$7$"),
            ("E", r"$8$"),
        ],
        "answer": "B",
    },
    {
        "no": 85,
        "day": 6,
        "topic": "Geniş Aralıkta Fark Kümesinin Eleman Sayısı (Sayfa 40 / Örnek 23)",
        "text": (
            r"$A = \{x \mid -100 \leq x < 200,\; x = 5k,\; k \in \mathbb{Z}\}$<br/>"
            r"$B = \{x \mid 40 < x \leq 250,\; x = 4k,\; k \in \mathbb{Z}\}$<br/>"
            r"kümeleri veriliyor. <b>Buna göre $s(A \setminus B)$ değeri kaçtır?</b>"
        ),
        "options": [
            ("A", r"$50$"),
            ("B", r"$51$"),
            ("C", r"$52$"),
            ("D", r"$53$"),
            ("E", r"$54$"),
        ],
        "answer": "D",
    },
    {
        "no": 86,
        "day": 6,
        "topic": "Sayı Kümeleri Üyelik Tablosu (Sayfa 38 / Örnek 7)",
        "table_data": [
            ["Sayı", r"$\mathbb{N}$", r"$\mathbb{Z}$", r"$\mathbb{Q}$", r"$\mathbb{R}$"],
            [r"$-5$", "", "", "", ""],
            [r"$\sqrt{9}$", "", "", "", ""],
            [r"$1{,}\overline{2}$", "", "", "", ""],
            [r"$\sqrt{7}$", "", "", "", ""],
        ],
        "text": (
            r"Yukarıdaki tabloda her sayının elemanı olduğu sayı kümesinin kutucuğuna bir adet <b>✓</b> işareti konulacaktır.<br/>"
            r"<b>Tablo doğru biçimde doldurulduğunda toplam kaç adet ✓ işareti konulmuş olur?</b>"
        ),
        "options": [
            ("A", r"$9$"),
            ("B", r"$10$"),
            ("C", r"$11$"),
            ("D", r"$12$"),
            ("E", r"$13$"),
        ],
        "answer": "B",
    },
    {
        "no": 87,
        "day": 6,
        "topic": "Evrensel Kümede Tümleyen Eleman Sayısı (Sayfa 40 / Örnek 17)",
        "text": (
            r"Bir kütüphanede $1$'den $50$'ye kadar numaralandırılmış raflar vardır. Numarası $20$'den küçük ve tek tam sayı olan raflar $A$ kümesini oluşturmaktadır.<br/>"
            r"<b>Buna göre $A$ kümesinin tümleyeni olan $A'$ kümesinin eleman sayısı $s(A')$ kaçtır?</b>"
        ),
        "options": [
            ("A", r"$32$"),
            ("B", r"$35$"),
            ("C", r"$36$"),
            ("D", r"$38$"),
            ("E", r"$40$"),
        ],
        "answer": "E",
    },
    {
        "no": 88,
        "day": 6,
        "topic": "Sayı Kümelerinde Alt Küme Analizi (Sayfa 39 / Örnek 10)",
        "text": (
            r"Aşağıda verilen alt küme ifadelerinden kaç tanesi <b>doğrudur</b>?<br/>"
            r"I. $\mathbb{N} \subset \mathbb{Z}^+$ &nbsp;&nbsp;&nbsp; II. $\mathbb{Z}^- \subset \mathbb{Q}$ &nbsp;&nbsp;&nbsp; III. $\mathbb{Q}' \not\subset \mathbb{Q}$<br/>"
            r"IV. $\{0, 1, 2, \dots, 9\} \subset \mathbb{N}$ &nbsp;&nbsp;&nbsp; V. $\mathbb{R} \subset \mathbb{Q}$"
        ),
        "options": [
            ("A", r"$1$"),
            ("B", r"$2$"),
            ("C", r"$3$"),
            ("D", r"$4$"),
            ("E", r"$5$"),
        ],
        "answer": "C",
    },
    {
        "no": 89,
        "day": 6,
        "topic": "Gölge Boyu Orantısı — Köklü İfadeler (Sayfa 32 / Örnek 48)",
        "diagram": "shadows_ratio",
        "text": (
            r"Günün aynı saatinde ayakta duran Efe ve Can'ın gölgelerinin uzunlukları sırasıyla $\sqrt{48}\text{ birim}$ ve $\sqrt{32}\text{ birim}$dir.<br/>"
            r"<b>Efe'nin boyu $\sqrt{192}\text{ birim}$ olduğuna göre, Can'ın boyu kaç birimdir?</b>"
        ),
        "options": [
            ("A", r"$8\sqrt{2}$"),
            ("B", r"$9\sqrt{2}$"),
            ("C", r"$10\sqrt{2}$"),
            ("D", r"$12\sqrt{2}$"),
            ("E", r"$16\sqrt{2}$"),
        ],
        "answer": "A",
    },
    {
        "no": 90,
        "day": 6,
        "topic": "Karesel Bahçede Bölüm Alanı Hesaplama (Sayfa 35 / Soru 3)",
        "diagram": "arsa_125",
        "text": (
            r"Alanı $125\text{ m}^2$ olan kare bahçe ①, ② ve ③ numaralı üç bölüme ayrılmıştır. Üstteki ① numaralı dikdörtgen bölümün alanı $25\text{ m}^2$, ② numaralı bölüm ise <b>kare</b>dir.<br/>"
            r"<b>Buna göre ③ numaralı bölümün alanı kaç $\text{m}^2$'dir?</b>"
        ),
        "options": [
            ("A", r"$12$"),
            ("B", r"$15$"),
            ("C", r"$16$"),
            ("D", r"$18$"),
            ("E", r"$20$"),
        ],
        "answer": "E",
    },

    # =========================================================================
    # TEST 7 (25 ARALIK 2026 CUMA) — SORULAR 91 - 105 (BÜYÜK SENTEZ DENEMESİ)
    # =========================================================================
    {
        "no": 91,
        "day": 7,
        "topic": "Üslü İfadelerde İşaret ve Kuvvet İşlemleri",
        "text": (
            r"$$\dfrac{(-3)^4 \cdot 9^{-2} \cdot (-27)^3}{(-3)^{-5} \cdot 81^2}$$"
            r"<b>işleminin sonucu aşağıdakilerden hangisidir?</b>"
        ),
        "options": [
            ("A", r"$-3^6$"),
            ("B", r"$3^5$"),
            ("C", r"$3^6$"),
            ("D", r"$3^7$"),
            ("E", r"$-3^7$"),
        ],
        "answer": "C",
    },
    {
        "no": 92,
        "day": 7,
        "topic": "Üslü Toplama Denklemi ve Köklü Değer",
        "text": (
            r"$2^{x - 1} + 2^x + 2^{x + 1} = 224$<br/>"
            r"denklemini sağlayan $x$ gerçek sayısı için <b>$\sqrt{x + 3} + x$ ifadesinin değeri kaçtır?</b>"
        ),
        "options": [
            ("A", r"$6$"),
            ("B", r"$7$"),
            ("C", r"$8$"),
            ("D", r"$9$"),
            ("E", r"$10$"),
        ],
        "answer": "D",
    },
    {
        "no": 93,
        "day": 7,
        "topic": "Üslü İfadelerde Basamak Sayısı",
        "text": (
            r"$8^4 \cdot 25^6 \cdot 7$<br/>"
            r"<b>sayısı kaç basamaklı bir doğal sayıdır?</b>"
        ),
        "options": [
            ("A", r"$12$"),
            ("B", r"$13$"),
            ("C", r"$14$"),
            ("D", r"$15$"),
            ("E", r"$16$"),
        ],
        "answer": "B",
    },
    {
        "no": 94,
        "day": 7,
        "topic": "Eşlenik Paydalı Çıkarma İşlemi (Sayfa 34 / Örnek 52-53)",
        "text": (
            r"$$\dfrac{8}{\sqrt{7} - \sqrt{3}} - \dfrac{4}{\sqrt{7} + \sqrt{3}} - \sqrt{7}$$"
            r"<b>işleminin sonucu aşağıdakilerden hangisidir?</b>"
        ),
        "options": [
            ("A", r"$3\sqrt{3}$"),
            ("B", r"$2\sqrt{3}$"),
            ("C", r"$\sqrt{3}$"),
            ("D", r"$\sqrt{7}$"),
            ("E", r"$2\sqrt{7}$"),
        ],
        "answer": "A",
    },
    {
        "no": 95,
        "day": 7,
        "topic": "Yüksek Kuvvetli Eşlenik İşlemi (Sayfa 34 / Örnek 56)",
        "text": (
            r"$(\sqrt{8} - \sqrt{7})^{20} \cdot (\sqrt{8} + \sqrt{7})^{21} - (\sqrt{8} - \sqrt{7})$<br/>"
            r"<b>işleminin sonucu aşağıdakilerden hangisidir?</b>"
        ),
        "options": [
            ("A", r"$2\sqrt{2}$"),
            ("B", r"$4\sqrt{2}$"),
            ("C", r"$\sqrt{7}$"),
            ("D", r"$2\sqrt{7}$"),
            ("E", r"$4\sqrt{7}$"),
        ],
        "answer": "D",
    },
    {
        "no": 96,
        "day": 7,
        "topic": "İç İçe Köklerde Üslü Eşitlik (Sayfa 32 / Örnek 43)",
        "text": (
            r"$\sqrt{3 \cdot \sqrt{3 \cdot \sqrt{3}}} = 3^a$<br/>"
            r"<b>eşitliğini sağlayan $a$ rasyonel sayısı kaçtır?</b>"
        ),
        "options": [
            ("A", r"$\dfrac{3}{8}$"),
            ("B", r"$\dfrac{5}{8}$"),
            ("C", r"$\dfrac{7}{8}$"),
            ("D", r"$\dfrac{3}{4}$"),
            ("E", r"$\dfrac{9}{8}$"),
        ],
        "answer": "C",
    },
    {
        "no": 97,
        "day": 7,
        "topic": "Koşullu Aralıkta Köklü Çarpımı Tam Sayı Yapma (Sayfa 35)",
        "text": (
            r"$A$ bir tam sayı olmak üzere, $\sqrt{50} \cdot \sqrt{A}$ çarpımının sonucu bir tam sayıdır.<br/>"
            r"<b>$10 < A < 130$ olduğuna göre, $A$'nın alabileceği kaç farklı tam sayı değeri vardır?</b>"
        ),
        "options": [
            ("A", r"$5$"),
            ("B", r"$6$"),
            ("C", r"$7$"),
            ("D", r"$8$"),
            ("E", r"$9$"),
        ],
        "answer": "B",
    },
    {
        "no": 98,
        "day": 7,
        "topic": "Üslü Kural ve Doğal Sayı Koşullu Küme (Sayfa 37 / Örnek 5)",
        "text": (
            r"$A = \{x \mid -2 \leq x < 4,\; x \in \mathbb{N}\}$<br/>"
            r"$B = \{y \mid y = 2^x + 1,\; x \in A\}$<br/>"
            r"kümeleri veriliyor. <b>Buna göre $B$ kümesinin elemanları toplamı kaçtır?</b>"
        ),
        "options": [
            ("A", r"$13$"),
            ("B", r"$15$"),
            ("C", r"$16$"),
            ("D", r"$17$"),
            ("E", r"$19$"),
        ],
        "answer": "E",
    },
    {
        "no": 99,
        "day": 7,
        "topic": "Köklü İfadelerde Rasyonel / İrrasyonel Ayırt Etme (Sayfa 38)",
        "text": (
            r"$x = \sqrt{12} - \sqrt{3}$, &nbsp; $y = (\sqrt{5} - 2)(\sqrt{5} + 2)$, &nbsp; $z = \dfrac{\sqrt{18}}{\sqrt{8}}$, &nbsp; $t = \sqrt[3]{-8} + \sqrt{4}$, &nbsp; $w = 0{,}\overline{9}$<br/>"
            r"<b>Yukarıdaki sayılardan hangisi irrasyonel sayılar ($\mathbb{Q}'$) kümesinin bir elemanıdır?</b>"
        ),
        "options": [
            ("A", r"$x$"),
            ("B", r"$y$"),
            ("C", r"$z$"),
            ("D", r"$t$"),
            ("E", r"$w$"),
        ],
        "answer": "A",
    },
    {
        "no": 100,
        "day": 7,
        "topic": "Geniş Aralıkta Küme Birleşimi Eleman Sayısı (Sayfa 40 / Örnek 21)",
        "text": (
            r"$A = \{x \mid -24 \leq x < 72,\; x = 6k,\; k \in \mathbb{Z}\}$<br/>"
            r"$B = \{x \mid 0 < x \leq 80,\; x = 8k,\; k \in \mathbb{Z}\}$<br/>"
            r"kümeleri veriliyor. <b>Buna göre $s(A \cup B)$ değeri kaçtır?</b>"
        ),
        "options": [
            ("A", r"$22$"),
            ("B", r"$23$"),
            ("C", r"$24$"),
            ("D", r"$25$"),
            ("E", r"$26$"),
        ],
        "answer": "C",
    },
    {
        "no": 101,
        "day": 7,
        "topic": "Evrensel Kümede Tümleyen ile Kesişim (Sayfa 40 / Örnek 16-17)",
        "text": (
            r"$E = \{x \mid 1 \leq x \leq 30,\; x \in \mathbb{N}\}$ evrensel kümesinin alt kümeleri,<br/>"
            r"$A = \{x \mid x = 5k,\; k \in \mathbb{Z}^+\}$ ve $B = \{x \mid x \leq 15,\; x \in E\}$ olarak veriliyor.<br/>"
            r"<b>Buna göre $s(A' \cap B)$ değeri kaçtır?</b>"
        ),
        "options": [
            ("A", r"$8$"),
            ("B", r"$9$"),
            ("C", r"$10$"),
            ("D", r"$11$"),
            ("E", r"$12$"),
        ],
        "answer": "E",
    },
    {
        "no": 102,
        "day": 7,
        "topic": "Gerçek Sayı Kümeleri Doğruluk Önermeleri (Sayfa 38-39)",
        "text": (
            r"Gerçek sayılarla ilgili aşağıdaki ifadelerden hangileri <b>her zaman doğrudur</b>?<br/>"
            r"I. Her doğal sayı bir tam sayıdır.<br/>"
            r"II. İki irrasyonel sayının toplamı her zaman irrasyoneldir.<br/>"
            r"III. Sıfırdan farklı bir rasyonel sayı ile bir irrasyonel sayının çarpımı irrasyoneldir.<br/>"
            r"IV. $\mathbb{Z}^+ \cup \mathbb{Z}^- = \mathbb{Z}$"
        ),
        "options": [
            ("A", r"I ve II"),
            ("B", r"I ve III"),
            ("C", r"II ve III"),
            ("D", r"I, III ve IV"),
            ("E", r"I, II ve III"),
        ],
        "answer": "B",
    },
    {
        "no": 103,
        "day": 7,
        "topic": "Üslü ve Köklü Sınırlı Kümelerin Kesişimi",
        "text": (
            r"$K = \{x \in \mathbb{Z} \mid 2^2 < x \leq \sqrt{150}\}$<br/>"
            r"$L = \{x \in \mathbb{Z} \mid -\sqrt{10} < x < 3^2\}$<br/>"
            r"kümeleri veriliyor. <b>Buna göre $K \cap L$ kümesinin elemanları toplamı kaçtır?</b>"
        ),
        "options": [
            ("A", r"$26$"),
            ("B", r"$28$"),
            ("C", r"$30$"),
            ("D", r"$32$"),
            ("E", r"$35$"),
        ],
        "answer": "A",
    },
    {
        "no": 104,
        "day": 7,
        "topic": "Dikdörtgen Ekleme ile Tam Sayı Alan (Sayfa 35 / Soru 2)",
        "diagram": "rect_add_tiles_7",
        "text": (
            r"Birer kenarı $10 - 3\sqrt{7}$ birim olan mavi dikdörtgenin diğer kenarı $10 - \sqrt{7}$ birimdir. Bu dikdörtgenin yanına genişliği $\sqrt{7}$ birim olan özdeş turuncu şeritlerden $m$ tane eklendiğinde toplam alan bir <b>tam sayı</b> olmaktadır.<br/>"
            r"<b>Buna göre $m$ değeri kaçtır?</b>"
        ),
        "options": [
            ("A", r"$1$"),
            ("B", r"$2$"),
            ("C", r"$3$"),
            ("D", r"$4$"),
            ("E", r"$5$"),
        ],
        "answer": "D",
    },
    {
        "no": 105,
        "day": 7,
        "topic": "Özdeş İki Cetvelde Birim Dönüşümü — Mila/Sena (Sayfa 36)",
        "diagram": "rulers_mila_sena",
        "text": (
            r"Özdeş iki tahtadan sarı cetvel $3$ eş parçaya (birim: mila, $1$ bölme $= \sqrt{18}$ mila), "
            r"yeşil cetvel ise $9$ eş parçaya (birim: sena, $3$ bölme $= \sqrt{72}$ sena) bölünmüştür.<br/>"
            r"<b>Sarı cetvelde tam $2$ bölme uzunluğundaki bir şeridin uzunluğu kaç senadır?</b>"
        ),
        "options": [
            ("A", r"$6\sqrt{2}$"),
            ("B", r"$8\sqrt{2}$"),
            ("C", r"$9\sqrt{2}$"),
            ("D", r"$10\sqrt{2}$"),
            ("E", r"$12\sqrt{2}$"),
        ],
        "answer": "E",
    },
]

