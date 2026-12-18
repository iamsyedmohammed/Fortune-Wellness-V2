import re

chev = '<i class="fas fa-chevron-right" style="color: #C9A24B; font-size: 11px; margin-right: 8px;" aria-hidden="true"></i>'

new_footer_contact = '''        <div style="display: flex; flex-direction: column; gap: 12px; font-size: 14px; color: #C8C1B2">
          <span style="font-size: 12px; letter-spacing: 0.2em; text-transform: uppercase; color: #C9A24B; font-weight: 600; margin-bottom: 4px">Contact</span>
          <a href="https://www.google.com/maps/search/?api=1&query=Fortune+Wellness+Salon+And+Spa+Ameerpet+Hyderabad" target="_blank" rel="noopener" style="color: #C8C1B2; display: flex; align-items: flex-start; gap: 10px;"><i class="fas fa-map-marker-alt" style="color: #C9A24B; margin-top: 4px; width: 14px; text-align: center;" aria-hidden="true"></i><span>Pillar No. 1443, Bombay Juice Building, 3rd Floor, Ameerpet, Hyderabad</span></a>
          <a href="tel:+916304511920" style="color: #C8C1B2; display: flex; align-items: center; gap: 10px;"><i class="fas fa-phone" style="color: #C9A24B; width: 14px; text-align: center;" aria-hidden="true"></i><span>+91 63045 11920</span></a>
          <a href="mailto:fortunewellnessspa573@gmail.com" style="color: #C8C1B2; display: flex; align-items: center; gap: 10px; overflow-wrap: anywhere;"><i class="fas fa-envelope" style="color: #C9A24B; width: 14px; text-align: center; flex-shrink: 0;" aria-hidden="true"></i><span>fortunewellnessspa573@gmail.com</span></a>
          <span style="display: flex; align-items: center; gap: 10px;"><i class="fas fa-clock" style="color: #C9A24B; width: 14px; text-align: center;" aria-hidden="true"></i><span>Daily 10:00 AM – 10:00 PM</span></span>
        </div>'''

for fname in ['index.html', 'services.html', 'gallery.html', 'reviews.html', 'offers.html', 'contact.html']:
    with open(fname, 'r', encoding='utf-8') as f:
        s = f.read()

    # 1. Replace all occurrences of old phone number with +91 63045 11920
    s = s.replace('916300020335', '916304511920')
    s = s.replace('+91 63000 20335', '+91 63045 11920')

    # 2. Replace footer Contact column
    s = re.sub(
        r'<div style="display: flex; flex-direction: column; gap: 10px; font-size: 14px; color: #C8C1B2">\s*<span[^>]*>Contact</span>[\s\S]*?</div>',
        new_footer_contact,
        s,
        count=1
    )

    # 3. Add chevron-right to Quick links and Our services in footer
    def add_chev_to_footer(m):
        footer_block = m.group(0)
        for label in ['Home', 'Services', 'Offers', 'Gallery', 'Reviews', 'Contact',
                      'Swedish Massage', 'Deep Tissue Massage', 'Aroma Therapy',
                      'Signature Massage', 'Four Hands Massage', 'Tantra Massage']:
            footer_block = footer_block.replace(f'>{label}</a>', f'>{chev}{label}</a>')
        return footer_block

    s = re.sub(r'<footer[\s\S]*?</footer>', add_chev_to_footer, s, count=1)

    with open(fname, 'w', encoding='utf-8') as f:
        f.write(s)
    print(f'Updated {fname}')
