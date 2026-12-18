btn_css = '''    .btn-book { transition: all 0.25s ease; }
    .btn-book:hover { background: #C9A24B !important; border-color: #C9A24B !important; color: #0E0D0B !important; transform: translateY(-2px); box-shadow: 0 6px 16px rgba(201, 162, 75, 0.25); }
    .btn-book i { transition: transform 0.25s ease; }
    .btn-book:hover i { transform: translateX(3px); }'''

# 1. offers.html
with open('offers.html', 'r', encoding='utf-8') as f:
    s = f.read()
s = s.replace('a:hover { color: #F0D58E; }', 'a:hover { color: #F0D58E; }\n' + btn_css, 1)
for label in ['Call to Avail Offer', 'Book This Combo', 'Reserve Now', 'Book Your Slot', 'Call to Book']:
    s = s.replace(f'font-weight: 700">{label}</a>', f'font-weight: 700" class="btn-book">{label}</a>')
s = s.replace('font-weight: 600">WhatsApp us</a>', 'font-weight: 600" class="btn-book">WhatsApp us</a>')
with open('offers.html', 'w', encoding='utf-8') as f:
    f.write(s)

# 2. gallery.html
with open('gallery.html', 'r', encoding='utf-8') as f:
    s = f.read()
s = s.replace('a:hover { color: #F0D58E; }', 'a:hover { color: #F0D58E; }\n' + btn_css, 1)
s = s.replace('font-weight: 600">WhatsApp us</a>', 'font-weight: 600" class="btn-book">WhatsApp us</a>')
with open('gallery.html', 'w', encoding='utf-8') as f:
    f.write(s)

# 3. reviews.html
with open('reviews.html', 'r', encoding='utf-8') as f:
    s = f.read()
s = s.replace('a:hover { color: #F0D58E; }', 'a:hover { color: #F0D58E; }\n' + btn_css, 1)
s = s.replace('font-size: 14px">View all on Google</a>', 'font-size: 14px" class="btn-book">View all on Google</a>')
s = s.replace('font-weight: 600">Leave a review</a>', 'font-weight: 600" class="btn-book">Leave a review</a>')
with open('reviews.html', 'w', encoding='utf-8') as f:
    f.write(s)

# 4. contact.html
with open('contact.html', 'r', encoding='utf-8') as f:
    s = f.read()
s = s.replace('<span aria-hidden="true" style="color: #C9A24B">→</span>', '<i class="fas fa-arrow-right" style="color: #C9A24B;" aria-hidden="true"></i>')
with open('contact.html', 'w', encoding='utf-8') as f:
    f.write(s)

print('Updated offers.html, gallery.html, reviews.html, contact.html')
