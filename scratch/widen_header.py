for fname in ['index.html', 'services.html', 'gallery.html', 'reviews.html', 'offers.html', 'contact.html']:
    with open(fname, 'r', encoding='utf-8') as f:
        s = f.read()
    old = '<div class="wrap" style="display: flex; align-items: center; justify-content: space-between; gap: 24px; height: 80px; position: relative;">'
    new = '<div class="wrap" style="max-width: 1400px; padding: 0 32px; display: flex; align-items: center; justify-content: space-between; gap: 24px; height: 80px; position: relative;">'
    if old in s:
        s = s.replace(old, new, 1)
        with open(fname, 'w', encoding='utf-8') as f:
            f.write(s)
        print(f'Updated {fname}')
    else:
        print(f'Skipped {fname}')
