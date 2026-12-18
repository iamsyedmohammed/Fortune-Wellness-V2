import re

new_mobile_css = '''    @media (max-width: 820px) {
      .header-call-btn { display: none !important; }
      .navlinks {
        display: none !important;
        position: absolute;
        top: 84px;
        left: 16px;
        right: 16px;
        background: #12110D;
        border: 1px solid #3A3426;
        border-radius: 16px;
        box-shadow: 0 24px 60px rgba(0, 0, 0, 0.85);
        flex-direction: column;
        padding: 12px;
        gap: 4px !important;
        z-index: 1001;
      }
      .navlinks.open { display: flex !important; }
      .navlinks a {
        padding: 14px 18px !important;
        border-radius: 10px;
        border-bottom: none !important;
        font-size: 16px;
        font-weight: 500;
        transition: background 0.2s ease, color 0.2s ease;
      }
      .navlinks a:hover {
        background: rgba(201, 162, 75, 0.14);
        color: #D8B565 !important;
      }
      .mobile-toggle { display: inline-flex; }'''

for fname in ['index.html', 'services.html', 'gallery.html', 'reviews.html', 'offers.html', 'contact.html']:
    with open(fname, 'r', encoding='utf-8') as f:
        s = f.read()

    s = re.sub(
        r'@media \(max-width: 820px\) \{[\s\S]*?\.mobile-toggle \{ display: inline-flex; \}',
        new_mobile_css.strip(),
        s,
        count=1
    )

    with open(fname, 'w', encoding='utf-8') as f:
        f.write(s)
    print(f'Updated {fname}')
