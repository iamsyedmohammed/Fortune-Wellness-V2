target = '<a href="tel:+916300020335" style="color: #C8C1B2">+91 63000 20335</a>'
replacement = '''<a href="tel:+916300020335" style="color: #C8C1B2">+91 63000 20335</a>
          <a href="tel:+916304511920" style="color: #C8C1B2">+91 63045 11920</a>
          <a href="mailto:fortunewellnessspa573@gmail.com" style="color: #C8C1B2; overflow-wrap: anywhere;">fortunewellnessspa573@gmail.com</a>'''

for fname in ['index.html', 'services.html', 'gallery.html', 'reviews.html', 'offers.html', 'contact.html']:
    with open(fname, 'r', encoding='utf-8') as f:
        s = f.read()
    if target in s:
        s = s.replace(target, replacement, 1)
        with open(fname, 'w', encoding='utf-8') as f:
            f.write(s)
        print(f'Updated {fname}')
    else:
        print(f'Skipped {fname}')
