import re

for fname in ['index.html', 'services.html', 'gallery.html', 'reviews.html', 'offers.html', 'contact.html']:
    with open(fname, 'r', encoding='utf-8') as f:
        s = f.read()
    s_new = re.sub(
        r'\s*<div style="display: flex; gap: 20px">\s*<a href="https://www\.google\.com/maps\?q=Fortune\+Wellness\+Spa\+Ameerpet"[^>]*>Google</a>\s*<a href="https://wa\.me/916300020335"[^>]*>WhatsApp</a>\s*</div>',
        '',
        s
    )
    if s_new != s:
        with open(fname, 'w', encoding='utf-8') as f:
            f.write(s_new)
        print(f'Updated {fname}')
    else:
        print(f'Skipped {fname}')
