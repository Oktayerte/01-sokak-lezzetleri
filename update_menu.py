import re

html_content = """        <!-- Filtre Butonları -->
        <div class="menu-filters">
            <button class="filter-btn active" data-filter="all">Tümü</button>
            <button class="filter-btn" data-filter="kebap">Kebap Çeşitleri</button>
            <button class="filter-btn" data-filter="tavuk">Tavuk</button>
            <button class="filter-btn" data-filter="tava">Tava</button>
            <button class="filter-btn" data-filter="pide">Pide & Lahmacun</button>
            <button class="filter-btn" data-filter="diger">Sokak Lezzetleri</button>
            <button class="filter-btn" data-filter="tatli">Tatlılar</button>
            <button class="filter-btn" data-filter="icecek">İçecekler</button>
            <button class="filter-btn" data-filter="vitamin">Vitamin</button>
        </div>

        <!-- ── KEBAP ÇEŞİTLERİ ── -->
        <div class="menu-category kebap">
            <div class="menu-category-header">
                <div class="cat-icon"><i class="fas fa-fire-flame-curved"></i></div>
                <h3>Kebap Çeşitleri</h3>
                <div class="cat-line"></div>
            </div>
            <div class="menu-row"><span class="menu-row-name">Kebap Servis (150 Gr.)</span><span class="menu-row-dots"></span><span class="menu-row-price">510 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Kebap Dürüm (130 Gr.)</span><span class="menu-row-dots"></span><span class="menu-row-price">450 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Kaburga Servis (150 Gr.)</span><span class="menu-row-dots"></span><span class="menu-row-price">560 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Kaburga Dürüm (150 Gr.)</span><span class="menu-row-dots"></span><span class="menu-row-price">480 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Kuşbaşı Servis (150 Gr.)</span><span class="menu-row-dots"></span><span class="menu-row-price">600 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Çöp Şiş Servis (180 Gr.)</span><span class="menu-row-dots"></span><span class="menu-row-price">600 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Çöp Şiş Dürüm (130 Gr.)</span><span class="menu-row-dots"></span><span class="menu-row-price">480 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Ciğer Servis (150 Gr.)</span><span class="menu-row-dots"></span><span class="menu-row-price">610 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Ciğer Dürüm (130 Gr.)</span><span class="menu-row-dots"></span><span class="menu-row-price">500 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Kemikli Kaburga (250 Gr.)</span><span class="menu-row-dots"></span><span class="menu-row-price">700 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Kuzu Pirzola (300 Gr.)</span><span class="menu-row-dots"></span><span class="menu-row-price">750 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Yağlı Kara (150 Gr.)</span><span class="menu-row-dots"></span><span class="menu-row-price">820 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Patlıcan Kebap (180 Gr. Kıyma + Patlıcan)</span><span class="menu-row-dots"></span><span class="menu-row-price">750 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Beyti Kebap (150 Gr.)</span><span class="menu-row-dots"></span><span class="menu-row-price">720 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Beyti Sarma (180 Gr. Kıyma)</span><span class="menu-row-dots"></span><span class="menu-row-price">700 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Fırında Peyti (180 Gr. Kıyma)</span><span class="menu-row-dots"></span><span class="menu-row-price">720 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Özel Special (200 Gr.)</span><span class="menu-row-dots"></span><span class="menu-row-price">820 TL</span></div>
            <p style="color: var(--text-muted); font-size: 0.85rem; font-style: italic; margin-top: 10px; text-align: center;">* Kebaplarımız 4 çeşit meze ile servis edilir.</p>
        </div>

        <!-- ── TAVUK ÇEŞİTLERİ ── -->
        <div class="menu-category tavuk">
            <div class="menu-category-header">
                <div class="cat-icon"><i class="fas fa-drumstick-bite"></i></div>
                <h3>Tavuk Çeşitleri</h3>
                <div class="cat-line"></div>
            </div>
            <div class="menu-row"><span class="menu-row-name">Çıtır Kanat</span><span class="menu-row-dots"></span><span class="menu-row-price">470 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Tavuk Şiş</span><span class="menu-row-dots"></span><span class="menu-row-price">450 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Tavuk Göğüs</span><span class="menu-row-dots"></span><span class="menu-row-price">430 TL</span></div>
        </div>

        <!-- ── TAVA ÇEŞİTLERİ ── -->
        <div class="menu-category tava">
            <div class="menu-category-header">
                <div class="cat-icon"><i class="fas fa-fire-burner"></i></div>
                <h3>Tava Çeşitleri</h3>
                <div class="cat-line"></div>
            </div>
            <div class="menu-row"><span class="menu-row-name">Kuzu Tava (200 Gr. Kuzu Eti)</span><span class="menu-row-dots"></span><span class="menu-row-price">850 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Arap Tava (200 Gr. Kuzu Eti)</span><span class="menu-row-dots"></span><span class="menu-row-price">850 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Pirzola Tava (200 Gr. Kuzu Pirzola)</span><span class="menu-row-dots"></span><span class="menu-row-price">900 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Kanat Tava (200 Gr. Tavuk Kanat)</span><span class="menu-row-dots"></span><span class="menu-row-price">700 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Tavuk Tava (200 Gr. Tavuk But)</span><span class="menu-row-dots"></span><span class="menu-row-price">700 TL</span></div>
        </div>

        <!-- ── PİDE ÇEŞİTLERİ ── -->
        <div class="menu-category pide">
            <div class="menu-category-header">
                <div class="cat-icon"><i class="fas fa-pizza-slice"></i></div>
                <h3>Pide Çeşitleri</h3>
                <div class="cat-line"></div>
            </div>
            <div class="menu-row"><span class="menu-row-name">Kuşbaşı Pide</span><span class="menu-row-dots"></span><span class="menu-row-price">500 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Kuşbaşı / Kaşarlı Pide</span><span class="menu-row-dots"></span><span class="menu-row-price">550 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Kavurmalı Pide</span><span class="menu-row-dots"></span><span class="menu-row-price">530 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Kavurmalı Kaşarlı Pide</span><span class="menu-row-dots"></span><span class="menu-row-price">570 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Kıymalı Pide</span><span class="menu-row-dots"></span><span class="menu-row-price">460 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Kıymalı Kaşarlı Pide</span><span class="menu-row-dots"></span><span class="menu-row-price">510 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Kaşarlı Pide</span><span class="menu-row-dots"></span><span class="menu-row-price">430 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Sucuk Kaşarlı Pide</span><span class="menu-row-dots"></span><span class="menu-row-price">500 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Mantarlı Kaşarlı Pide</span><span class="menu-row-dots"></span><span class="menu-row-price">480 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Sebzeli Pide</span><span class="menu-row-dots"></span><span class="menu-row-price">450 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Karışık Pide</span><span class="menu-row-dots"></span><span class="menu-row-price">580 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Pastırma Kaşarlı Pide</span><span class="menu-row-dots"></span><span class="menu-row-price">620 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Adana Usulü Peynirli Pide</span><span class="menu-row-dots"></span><span class="menu-row-price">530 TL</span></div>
        </div>

        <!-- ── LAHMACUN ÇEŞİTLERİ ── -->
        <div class="menu-category pide">
            <div class="menu-category-header">
                <div class="cat-icon"><i class="fas fa-bread-slice"></i></div>
                <h3>Lahmacun Çeşitleri</h3>
                <div class="cat-line"></div>
            </div>
            <div class="menu-row"><span class="menu-row-name">Adana Usulü Lahmacun</span><span class="menu-row-dots"></span><span class="menu-row-price">500 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Lahmacun</span><span class="menu-row-dots"></span><span class="menu-row-price">180 TL</span></div>
        </div>

        <!-- ── DİĞER LEZZETLER ── -->
        <div class="menu-category diger">
            <div class="menu-category-header">
                <div class="cat-icon"><i class="fas fa-star"></i></div>
                <h3>Diğer Lezzetler</h3>
                <div class="cat-line"></div>
            </div>
            <div class="menu-row"><span class="menu-row-name">Adana İçli Köfte</span><span class="menu-row-dots"></span><span class="menu-row-price">230 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Şırdan</span><span class="menu-row-dots"></span><span class="menu-row-price">340 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Mumbar</span><span class="menu-row-dots"></span><span class="menu-row-price">390 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Çiğ Köfte</span><span class="menu-row-dots"></span><span class="menu-row-price">300 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Çorba</span><span class="menu-row-dots"></span><span class="menu-row-price">140 TL</span></div>
        </div>

        <!-- ── TATLI ÇEŞİTLERİ ── -->
        <div class="menu-category tatli">
            <div class="menu-category-header">
                <div class="cat-icon"><i class="fas fa-ice-cream"></i></div>
                <h3>Tatlı Çeşitleri</h3>
                <div class="cat-line"></div>
            </div>
            <div class="menu-row"><span class="menu-row-name">Künefe</span><span class="menu-row-dots"></span><span class="menu-row-price">250 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Katmer</span><span class="menu-row-dots"></span><span class="menu-row-price">300 TL</span></div>
        </div>

        <!-- ── SOĞUK İÇECEKLER ── -->
        <div class="menu-category icecek">
            <div class="menu-category-header">
                <div class="cat-icon"><i class="fas fa-glass-water"></i></div>
                <h3>Soğuk İçecekler</h3>
                <div class="cat-line"></div>
            </div>
            <div class="menu-row"><span class="menu-row-name">Coca Cola (330 cl)</span><span class="menu-row-dots"></span><span class="menu-row-price">85 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Sprite (330 cl)</span><span class="menu-row-dots"></span><span class="menu-row-price">85 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Fanta (330 cl)</span><span class="menu-row-dots"></span><span class="menu-row-price">85 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Ice Tea (330 cl)</span><span class="menu-row-dots"></span><span class="menu-row-price">85 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Meyveli Soda (200 cl)</span><span class="menu-row-dots"></span><span class="menu-row-price">60 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Soda (200 cl)</span><span class="menu-row-dots"></span><span class="menu-row-price">55 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Su (0,5 cl)</span><span class="menu-row-dots"></span><span class="menu-row-price">30 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Çay (Bardakta)</span><span class="menu-row-dots"></span><span class="menu-row-price">30 TL</span></div>
        </div>

        <!-- ── VİTAMİN ── -->
        <div class="menu-category vitamin">
            <div class="menu-category-header">
                <div class="cat-icon"><i class="fas fa-lemon"></i></div>
                <h3>Vitamin</h3>
                <div class="cat-line"></div>
            </div>
            <div class="menu-row"><span class="menu-row-name">Ev Yapımı Limonata (330 cl)</span><span class="menu-row-dots"></span><span class="menu-row-price">140 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Ev Yapımı Şalgam (330 cl)</span><span class="menu-row-dots"></span><span class="menu-row-price">75 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Ev Yapımı Ayran (330 cl)</span><span class="menu-row-dots"></span><span class="menu-row-price">75 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Muzlu Süt (500 cl)</span><span class="menu-row-dots"></span><span class="menu-row-price">170 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Atom Muzlu Süt (500 cl)</span><span class="menu-row-dots"></span><span class="menu-row-price">260 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Muzlu Fıstıklı Süt (500 cl)</span><span class="menu-row-dots"></span><span class="menu-row-price">240 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Portakal Suyu (500 cl)</span><span class="menu-row-dots"></span><span class="menu-row-price">220 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Atom Meyve (330 cl)</span><span class="menu-row-dots"></span><span class="menu-row-price">180 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Nar Suyu (330 cl)</span><span class="menu-row-dots"></span><span class="menu-row-price">260 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Greyfurt (330 cl)</span><span class="menu-row-dots"></span><span class="menu-row-price">235 TL</span></div>
            <div class="menu-row"><span class="menu-row-name">Gripsavar (500 cl) (Portakal, greyfurt ve limon)</span><span class="menu-row-dots"></span><span class="menu-row-price">270 TL</span></div>
        </div>
"""

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Replace the title and description
content = re.sub(
    r'<title>.*?</title>',
    '<title>01 Sokak Lezzetleri</title>',
    content
)
content = re.sub(
    r'<meta name="description" content="[^"]*">',
    '<meta name="description" content="01 Sokak Lezzetleri - Kurtköy\'de gerçek Adana kebap, pide, lahmacun ve eşsiz sokak lezzetleri.">',
    content
)

# Replace the menu block
start_marker = "        <!-- Filtre Butonları -->"
end_marker = "        <div class=\"vat-note\">"
pattern = re.compile(rf"{start_marker}.*?(?={end_marker})", re.DOTALL)
content = pattern.sub(html_content + "\n", content)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)
