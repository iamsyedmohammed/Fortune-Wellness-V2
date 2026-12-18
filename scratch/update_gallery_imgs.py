import re

imgs = [
    'assets/img/Gallery Images/a1.jpg',
    'assets/img/Gallery Images/a2.jpg',
    'assets/img/Gallery Images/a3.jpg',
    'assets/img/Gallery Images/a4.jpg',
    'assets/img/Gallery Images/a5.jpg',
    'assets/img/Gallery Images/a6.jpg',
    'assets/img/Gallery Images/a7.jpg',
    'assets/img/Gallery Images/a8.jpg',
    'assets/img/Gallery Images/a11.jpg',
    'assets/img/Gallery Images/a14.jpg',
    'assets/img/Gallery Images/a16.jpg',
    'assets/img/Gallery Images/a18.jpg',
]

with open('gallery.html', 'r', encoding='utf-8') as f:
    html = f.read()

idx = 0
def repl(m):
    global idx
    if idx < len(imgs):
        new_src = imgs[idx]
        idx += 1
        return f'<img src="{new_src}"'
    return m.group(0)

# Only replace inside <section id="gallery" ... </section>
gal_match = re.search(r'(<section id="gallery"[\s\S]*?</section>)', html)
if gal_match:
    gal_sec = gal_match.group(1)
    gal_sec_new = re.sub(r'<img src="[^"]+"', repl, gal_sec)
    html = html.replace(gal_sec, gal_sec_new, 1)
    with open('gallery.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'Replaced {idx} images in gallery.html')
