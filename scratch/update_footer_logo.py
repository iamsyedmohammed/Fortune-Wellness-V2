logo_html = '<a href="/" style="display: inline-block; width: fit-content;"><img src="assets/img/logo.png" alt="Fortune Wellness Spa Logo" style="height: 64px; width: auto; object-fit: contain;"></a>'

for fname in ['index.html', 'services.html', 'gallery.html', 'reviews.html', 'offers.html', 'contact.html']:
    with open(fname, 'r', encoding='utf-8') as f:
        s = f.read()
    s_new = s.replace('<span style="font-family: \'Cormorant Garamond\', serif; font-size: 30px; font-weight: 600">Fortune</span>', logo_html)
    s_new = s_new.replace('<span style="font-family: \'Cormorant Garamond\', serif; font-size: 30px; font-weight: 600; color: #F3EEE4">Fortune</span>', logo_html)
    if s_new != s:
        with open(fname, 'w', encoding='utf-8') as f:
            f.write(s_new)
        print(f'Updated {fname}')
    else:
        print(f'Skipped {fname}')
