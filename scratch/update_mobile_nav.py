import re

modern_mobile_css = '''    @media (max-width: 820px) {
      .header-call-btn { display: none !important; }
      .navlinks {
        display: none !important;
        position: absolute;
        top: 80px;
        left: 16px;
        right: 16px;
        background: rgba(18, 17, 13, 0.97);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border: 1px solid #2A2620;
        border-radius: 12px;
        box-shadow: 0 24px 48px rgba(0, 0, 0, 0.65);
        flex-direction: column;
        padding: 16px;
        gap: 6px !important;
        z-index: 1001;
      }
      .navlinks.open { display: flex !important; }
      .navlinks a {
        padding: 12px 16px !important;
        border-radius: 8px;
        border-bottom: none !important;
        font-size: 15px;
        transition: background 0.2s ease, color 0.2s ease;
      }
      .navlinks a:hover {
        background: rgba(201, 162, 75, 0.12);
        color: #F3EEE4 !important;
      }
      .mobile-toggle { display: inline-flex; }'''

for fname in ['index.html', 'services.html', 'gallery.html', 'reviews.html', 'offers.html', 'contact.html']:
    with open(fname, 'r', encoding='utf-8') as f:
        s = f.read()

    # Add header-call-btn class to the Call Now button in header
    s = re.sub(
        r'(<div style="display: flex; align-items: center; gap: 12px;">\s*<a href="tel:\+916300020335")',
        r'\1 class="header-call-btn"',
        s,
        count=1
    )

    # Replace mobile @media navlinks block
    s = re.sub(
        r'@media \(max-width: 820px\) \{[\s\S]*?\.mobile-toggle \{\s*display: inline-flex;\s*\}',
        modern_mobile_css.strip(),
        s,
        count=1
    )

    with open(fname, 'w', encoding='utf-8') as f:
        f.write(s)
    print(f'Updated {fname}')
