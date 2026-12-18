star = '<i class="fas fa-star" aria-hidden="true"></i>'
five_stars = '<i class="fas fa-star" aria-hidden="true"></i><i class="fas fa-star" aria-hidden="true"></i><i class="fas fa-star" aria-hidden="true"></i><i class="fas fa-star" aria-hidden="true"></i><i class="fas fa-star" aria-hidden="true"></i>'

for fname in ['index.html', 'services.html', 'gallery.html', 'reviews.html', 'offers.html', 'contact.html']:
    with open(fname, 'r', encoding='utf-8') as f:
        s = f.read()
    s = s.replace('★★★★★', five_stars)
    s = s.replace('★', star)
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(s)
    print(f'{fname}: remaining ★ = {s.count("★")}')
