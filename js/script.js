/* ========================================
   SPLASH SCREEN – Açılış Ekranı
======================================== */
(function () {
    const splash = document.getElementById('splash');
    const body   = document.body;

    if (!splash) return;

    // Minimum gösterim süresi: 1000ms
    const MIN_SHOW = 1000;
    const startTime = Date.now();

    function hideSplash() {
        const elapsed = Date.now() - startTime;
        const delay   = Math.max(0, MIN_SHOW - elapsed);

        setTimeout(() => {
            splash.classList.add('hidden');
            body.classList.remove('splash-active');

            // DOM'dan tamamen kaldır
            setTimeout(() => {
                splash.remove();
            }, 750); // CSS transition süresiyle eşleşiyor
        }, delay);
    }

    // Sayfa tamamen yüklenince kapat
    if (document.readyState === 'complete') {
        hideSplash();
    } else {
        window.addEventListener('load', hideSplash, { once: true });
    }
})();

document.addEventListener('DOMContentLoaded', () => {


    /* ========================================
       NAVBAR – Scroll Effect
    ======================================== */
    const navbar = document.getElementById('navbar');

    const handleNavbarScroll = () => {
        navbar.classList.toggle('scrolled', window.scrollY > 60);
    };

    window.addEventListener('scroll', handleNavbarScroll, { passive: true });
    handleNavbarScroll(); // sayfa yenilenince anlık kontrol


    /* ========================================
       MOBILE MENU
    ======================================== */
    const hamburger = document.getElementById('hamburger');
    const navLinks  = document.getElementById('nav-links');
    const navItems  = document.querySelectorAll('.nav-links li a');

    hamburger.addEventListener('click', () => {
        const isOpen = navLinks.classList.toggle('active');
        const icon   = hamburger.querySelector('i');
        icon.classList.toggle('fa-bars',  !isOpen);
        icon.classList.toggle('fa-times',  isOpen);
    });

    navItems.forEach(item => {
        item.addEventListener('click', () => {
            navLinks.classList.remove('active');
            const icon = hamburger.querySelector('i');
            icon.classList.replace('fa-times', 'fa-bars');
        });
    });


    /* ========================================
       ACTIVE NAV LINK ON SCROLL
    ======================================== */
    const sections = document.querySelectorAll('section[id]');

    window.addEventListener('scroll', () => {
        let current = '';
        sections.forEach(section => {
            if (window.scrollY >= section.offsetTop - 220) {
                current = section.getAttribute('id');
            }
        });
        navItems.forEach(a => {
            a.classList.remove('active');
            if (a.getAttribute('href') === `#${current}`) {
                a.classList.add('active');
            }
        });
    }, { passive: true });


    /* ========================================
       MENU – Kategori Filtreleme
       Yeni yapı: .menu-category (all / tavuk / et / ...)
    ======================================== */
    const filterBtns   = document.querySelectorAll('.filter-btn');
    const menuCats     = document.querySelectorAll('.menu-category');

    // Başlangıç: tümünü göster
    menuCats.forEach(cat => cat.classList.add('show'));

    filterBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            filterBtns.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');

            const filter = btn.dataset.filter;

            menuCats.forEach(cat => {
                cat.classList.remove('show');
                // Kısa gecikme ile animasyonu sıfırla
                setTimeout(() => {
                    if (filter === 'all' || cat.classList.contains(filter)) {
                        cat.classList.add('show');
                    }
                }, 40);
            });
        });
    });


    /* ========================================
       SCROLL REVEAL ANIMATION
    ======================================== */
    const reveals = document.querySelectorAll('.reveal');

    const revealOnScroll = () => {
        const winH      = window.innerHeight;
        const threshold = 130;
        reveals.forEach(el => {
            if (el.getBoundingClientRect().top < winH - threshold) {
                el.classList.add('active');
            }
        });
    };

    window.addEventListener('scroll', revealOnScroll, { passive: true });
    revealOnScroll(); // ilk yükleme


    /* ========================================
       GALLERY – Yatay Kaydırma & Ok Butonları
    ======================================== */
    const track   = document.getElementById('galleryTrack');
    const prevBtn = document.getElementById('galleryPrev');
    const nextBtn = document.getElementById('galleryNext');

    if (track) {
        const SCROLL_AMT = 340;

        prevBtn?.addEventListener('click', () =>
            track.scrollBy({ left: -SCROLL_AMT, behavior: 'smooth' }));
        nextBtn?.addEventListener('click', () =>
            track.scrollBy({ left: SCROLL_AMT, behavior: 'smooth' }));

        // Fare sürükle-kaydır
        let isDragging = false, startX = 0, scrollLeft = 0;

        track.addEventListener('mousedown', e => {
            isDragging = true;
            startX     = e.pageX - track.offsetLeft;
            scrollLeft = track.scrollLeft;
        });
        track.addEventListener('mouseleave', () => { isDragging = false; });
        track.addEventListener('mouseup',    () => { isDragging = false; });
        track.addEventListener('mousemove',  e => {
            if (!isDragging) return;
            e.preventDefault();
            track.scrollLeft = scrollLeft - (e.pageX - track.offsetLeft - startX) * 1.5;
        });
    }


    /* ========================================
       GALLERY – Video: Görünce Yükle & Hover Oynat
    ======================================== */
    const videoItems = document.querySelectorAll('.gallery-item.is-video');

    // Intersection Observer: ekrana girince videoyu yükle
    const videoObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            const vid = entry.target.querySelector('video');
            if (!vid) return;

            if (entry.isIntersecting) {
                // preload="none" → görününce yükle
                if (vid.readyState === 0) {
                    vid.load();
                }
            }
        });
    }, { threshold: 0.2 });

    videoItems.forEach(item => {
        videoObserver.observe(item);

        const vid = item.querySelector('video');
        if (!vid) return;

        item.addEventListener('mouseenter', () => {
            vid.play().catch(() => {});
        });
        item.addEventListener('mouseleave', () => {
            vid.pause();
            vid.currentTime = 0;
        });
    });


    /* ========================================
       GALLERY – Lightbox
    ======================================== */
    const lightbox      = document.getElementById('galleryLightbox');
    const lightboxVideo = document.getElementById('lightboxVideo');
    const lightboxImg   = document.getElementById('lightboxImg');
    const closeBtn      = document.getElementById('lightboxClose');

    document.querySelectorAll('.gallery-item').forEach(item => {
        item.addEventListener('click', () => {
            const isVideo = item.dataset.type === 'video';

            if (isVideo) {
                const src = item.dataset.src || item.querySelector('source')?.getAttribute('src') || '';
                lightboxVideo.src = src;
                lightboxVideo.style.display = 'block';
                lightboxImg.style.display   = 'none';
            } else {
                const img = item.querySelector('img');
                lightboxImg.src             = img?.src || '';
                lightboxImg.style.display   = 'block';
                lightboxVideo.style.display  = 'none';
                lightboxVideo.pause();
                lightboxVideo.src = '';
            }

            lightbox.classList.add('open');
        });
    });

    const closeLightbox = () => {
        lightbox?.classList.remove('open');
        lightboxVideo.pause();
        lightboxVideo.src = '';
        lightboxImg.src   = '';
    };

    closeBtn?.addEventListener('click', closeLightbox);
    lightbox?.addEventListener('click', e => {
        if (e.target === lightbox) closeLightbox();
    });
    document.addEventListener('keydown', e => {
        if (e.key === 'Escape') closeLightbox();
    });

});
