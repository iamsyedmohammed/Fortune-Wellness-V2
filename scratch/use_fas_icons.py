import re

fa_link = '  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">\n'

files = ['index.html', 'services.html', 'gallery.html', 'reviews.html', 'offers.html', 'contact.html']

for fname in files:
    with open(fname, 'r', encoding='utf-8') as f:
        html = f.read()

    # 1. Add Font Awesome CDN if not present
    if 'font-awesome' not in html:
        html = html.replace('</head>', fa_link + '</head>', 1)

    # 2. Replace Call Now phone SVG
    html = re.sub(
        r'<svg width="16" height="16" viewBox="0 0 24 24"[^>]*><path d="M22 16\.9v3[^"]*"></path></svg>',
        '<i class="fas fa-phone" aria-hidden="true"></i>',
        html
    )

    # 3. Replace mobile menu toggle SVG
    html = re.sub(
        r'<svg width="20" height="20" viewBox="0 0 24 24"[^>]*><path d="M3 6h18M3 12h18M3 18h18"></path></svg>',
        '<i class="fas fa-bars" style="font-size: 18px;" aria-hidden="true"></i>',
        html
    )

    # 4. Replace floating WhatsApp SVG
    html = re.sub(
        r'<svg width="24" height="24" viewBox="0 0 24 24"[^>]*><path d="M21 11\.5a8\.4[^"]*"></path></svg>',
        '<i class="fab fa-whatsapp" style="font-size: 26px;" aria-hidden="true"></i>',
        html
    )

    # 5. index.html specific SVGs
    if fname == 'index.html':
        html = re.sub(
            r'<svg width="22" height="22" viewBox="0 0 24 24"[^>]*><circle cx="12" cy="8" r="4"></circle><path d="M4 21[^"]*"></path></svg>',
            '<i class="fas fa-user-md" style="color: #C9A24B; font-size: 18px; width: 22px; text-align: center;" aria-hidden="true"></i>',
            html
        )
        html = re.sub(
            r'<svg width="22" height="22" viewBox="0 0 24 24"[^>]*><path d="M12 3c4 5[^"]*"></path></svg>',
            '<i class="fas fa-leaf" style="color: #C9A24B; font-size: 18px; width: 22px; text-align: center;" aria-hidden="true"></i>',
            html
        )
        html = re.sub(
            r'<svg width="22" height="22" viewBox="0 0 24 24"[^>]*><path d="M3 11l9-7[^"]*"></path></svg>',
            '<i class="fas fa-spa" style="color: #C9A24B; font-size: 18px; width: 22px; text-align: center;" aria-hidden="true"></i>',
            html
        )
        html = re.sub(
            r'<svg width="22" height="22" viewBox="0 0 24 24"[^>]*><path d="M12 3l2\.7[^"]*"></path></svg>',
            '<i class="fas fa-star" style="color: #C9A24B; font-size: 18px; width: 22px; text-align: center;" aria-hidden="true"></i>',
            html
        )
        html = re.sub(
            r'<svg width="16" height="16" viewBox="0 0 24 24"[^>]*><path d="M5 12h14M13 6l6 6-6 6"></path></svg>',
            '<i class="fas fa-arrow-right" aria-hidden="true"></i>',
            html
        )

    # 6. services.html arrow SVG
    if fname == 'services.html':
        html = re.sub(
            r'<svg width="16" height="16" viewBox="0 0 24 24"[^>]*><path d="M5 12h14M13 6l6 6-6 6"></path></svg>',
            '<i class="fas fa-arrow-right" aria-hidden="true"></i>',
            html
        )

    # 7. offers.html clock SVGs
    if fname == 'offers.html':
        html = re.sub(
            r'<svg width="18" height="18" viewBox="0 0 24 24"[^>]*><circle cx="12" cy="12" r="9"></circle><path d="M12 7v5l3 2"></path></svg>',
            '<i class="fas fa-clock" style="color: #C9A24B; font-size: 16px;" aria-hidden="true"></i>',
            html
        )

    # 8. contact.html contact list SVGs
    if fname == 'contact.html':
        html = re.sub(
            r'<svg width="20" height="20" viewBox="0 0 24 24"[^>]*><path d="M22 16\.9v3[^"]*"></path></svg>',
            '<i class="fas fa-phone" style="color: #C9A24B; font-size: 18px;" aria-hidden="true"></i>',
            html
        )
        html = re.sub(
            r'<svg width="20" height="20" viewBox="0 0 24 24"[^>]*><path d="M21 11\.5a8\.4[^"]*"></path></svg>',
            '<i class="fab fa-whatsapp" style="color: #C9A24B; font-size: 20px;" aria-hidden="true"></i>',
            html
        )
        html = re.sub(
            r'<svg width="20" height="20" viewBox="0 0 24 24"[^>]*><rect x="3" y="5"[^>]*></rect><path d="M3 7l9 6 9-6"></path></svg>',
            '<i class="fas fa-envelope" style="color: #C9A24B; font-size: 18px;" aria-hidden="true"></i>',
            html
        )
        html = re.sub(
            r'<svg width="20" height="20" viewBox="0 0 24 24"[^>]*><path d="M12 21s-7-6\.2[^"]*"></path><circle cx="12" cy="9\.5" r="2\.5"></circle></svg>',
            '<i class="fas fa-map-marker-alt" style="color: #C9A24B; font-size: 18px;" aria-hidden="true"></i>',
            html
        )
        html = re.sub(
            r'<svg width="20" height="20" viewBox="0 0 24 24"[^>]*><circle cx="12" cy="12" r="9"></circle><path d="M12 7v5l3 2"></path></svg>',
            '<i class="fas fa-clock" style="color: #C9A24B; font-size: 18px;" aria-hidden="true"></i>',
            html
        )

    remaining = html.count('<svg')
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'{fname}: updated, remaining <svg>: {remaining}')
