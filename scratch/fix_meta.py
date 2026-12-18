import re

star_tag = '<i class="fas fa-star" aria-hidden="true"></i>'

for fname in ['index.html', 'services.html', 'gallery.html', 'reviews.html', 'offers.html', 'contact.html']:
    with open(fname, 'r', encoding='utf-8') as f:
        s = f.read()
    # Fix any <meta ...> that had star_tag injected inside it
    def fix_meta(m):
        return m.group(0).replace(star_tag, '★')
    s_new = re.sub(r'<meta\s+name="description"\s+content="[^"]*?' + re.escape(star_tag) + r'[^"]*?">', fix_meta, s)
    if s_new != s:
        with open(fname, 'w', encoding='utf-8') as f:
            f.write(s_new)
        print(f'Fixed meta tag in {fname}')
    else:
        print(f'OK: {fname}')
