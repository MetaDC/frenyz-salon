import re
import os

CUSTOM_SEO = {
    143: {
        'slug': 'short-hair-styling-ideas-for-women',
        'seo_title': 'Short Hair Styling Ideas for Women: Cuts and Finishes',
        'meta_desc': 'Explore short hair styling ideas for women, including bobs, pixie cuts, lobs, and finishes for casual, office, party, and wedding occasions at Frenyz Salon.',
        'keywords': 'short hair styling ideas for women, short haircuts for women, bob cut, pixie cut, salon in Vadodara'
    },
    144: {
        'slug': 'engagement-makeup-vadodara',
        'seo_title': 'Engagement Makeup in Vadodara: How to Choose Your Look',
        'meta_desc': 'Discover how to choose the right engagement makeup in Vadodara for your outfit, skin type, and ceremony timing. Book your consultation at Frenyz Salon.',
        'keywords': 'engagement makeup in Vadodara, engagement makeup artist in Vadodara, soft glam makeup, HD makeup, Frenyz Salon'
    }
}

def clean_line(line):
    # Remove stray <Cite .../> and <text></text> tags
    line = re.sub(r'\s*<Cite\b[^>]*/>', '', line)
    line = re.sub(r'<text></text>', '', line)
    return line.strip()

def parse_blogs(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    blog_blocks = re.split(r'\n+(?=Blog \d+ - )', content.strip())
    blogs = []
    
    dates = [
        "02 Dec, 2026", "05 Dec, 2026", "08 Dec, 2026", "11 Dec, 2026", "14 Dec, 2026",
        "17 Dec, 2026", "20 Dec, 2026", "23 Dec, 2026", "26 Dec, 2026", "29 Dec, 2026"
    ]
    
    TABLE_HEADERS = ['Comparison Factor', 'Nail Shape']

    for idx, block in enumerate(blog_blocks):
        lines = [clean_line(line) for line in block.split('\n')]
        if not lines:
            continue
            
        header = lines[0]
        match = re.match(r'Blog (\d+) - (.+)', header)
        if not match:
            print(f"Failed to parse header: {header}")
            continue
            
        blog_id = int(match.group(1))
        title = match.group(2).strip()
        
        seo_idx = None
        for i, l in enumerate(lines):
            if l == 'SEO Meta Elements':
                seo_idx = i
                break
                
        content_lines = lines[1:seo_idx] if seo_idx else lines[1:]
        seo_lines = lines[seo_idx:] if seo_idx else []
        seo_block = '\n'.join(seo_lines)
        
        if blog_id in CUSTOM_SEO:
            seo_title = CUSTOM_SEO[blog_id]['seo_title']
            meta_desc = CUSTOM_SEO[blog_id]['meta_desc']
            slug = CUSTOM_SEO[blog_id]['slug']
            keywords_str = CUSTOM_SEO[blog_id]['keywords']
        else:
            m_title = re.search(r'SEO Meta Title:\s*(.*)', seo_block)
            seo_title = m_title.group(1).strip() if m_title else title
            
            m_desc = re.search(r'Meta Description:\s*(.*)', seo_block)
            meta_desc = m_desc.group(1).strip() if m_desc else title
            
            m_slug = re.search(r'Suggested URL Slug:\s*(.*)', seo_block)
            slug = m_slug.group(1).strip() if m_slug else f"blog-{blog_id}"
            
            m_pri = re.search(r'Primary Keyword:\s*(.*)', seo_block)
            pri_kw = m_pri.group(1).strip() if m_pri else ""
            
            m_sec = re.findall(r'Secondary Keywords:\s*([\s\S]*?)(?:Search Intent:|$)', seo_block)
            sec_kws = []
            if m_sec:
                sec_kws = [k.strip() for k in m_sec[0].split('\n') if k.strip()]
                
            all_keywords = ([pri_kw] if pri_kw else []) + sec_kws
            keywords_str = ', '.join(all_keywords) if all_keywords else "beauty salon, salon, unisex salon"
        
        date_str = dates[idx] if idx < len(dates) else "01 Dec, 2026"
        
        elements = []
        i = 0
        in_faq = False
        
        H2_EXACT = {
            'Introduction',
            'Conclusion',
            'Frequently Asked Questions',
            'Root Touch-Up vs Global Hair Colour: Key Differences',
            'Factors to Consider Before Booking a Hair Colouring Service',
            'Get Shinier Hair with Professional Hair Treatments in Vadodara',
            'Popular Short Haircuts for Women',
            'Short Hair Styling Ideas for Different Occasions',
            'Tips for Maintaining and Styling Short Hair',
            'Get a Professional Short Haircut at Frenyz Salon, Vadodara',
            'Popular Engagement Makeup Looks for Women',
            'How to Choose Engagement Makeup According to Your Outfit',
            'How to Choose the Right Makeup Artist in Vadodara',
            'How to Prepare Your Skin Before the Engagement Ceremony',
            'Find Professional Engagement Makeup Services in Vadodara',
            'Nude Makeup vs Glam Makeup: Key Differences',
            'Professional Makeup Services at Frenyz Salon, Vadodara',
            'Professional Techniques to Prevent Eyeshadow Creasing',
            'Long-Wear Eye Makeup Tips for Different Occasions',
            'How to Maintain Eye Makeup Throughout the Day',
            'Professional Long-Wear Eye Makeup in Vadodara',
            'Professional Facial Treatments at Frenyz Salon, Vadodara',
            'Different Methods Used for Blackhead Removal',
            'Professional Skin Treatments at Frenyz Salon, Vadodara',
            'Popular Classic French Nail Extension Designs',
            'Modern French Nail Extension Variations',
            'How to Maintain French Nail Extensions',
            'French Nail Extension Services at Frenyz Salon, Vadodara',
            'Almond vs Coffin vs Square Nails: Key Differences',
            'How to Maintain Different Nail Shapes',
            'Professional Nail Extension Services at Frenyz Salon, Vadodara',
        }

        H3_EXACT = {
            'Choose Root Touch-Up If You Want to Maintain Your Existing Shade',
            'Choose Global Hair Colour If You Want an Overall Change',
            'Hair Texture and Thickness',
            'Face Shape and Personal Style',
            'Daily Styling Requirements',
            'Occasion and Outfit Preferences',
            'Pastel and Light-Coloured Outfits',
            'Red and Maroon Outfits',
            'Green and Blue Outfits',
            'Gold and Metallic Outfits',
            'Daytime Engagement Makeup',
            'Evening Engagement Makeup',
            'Gel French Nail Extensions',
            'Acrylic French Nail Extensions',
            'Choose Almond Nails for a Soft Appearance',
            'Choose Coffin Nails for a Statement Look',
            'Choose Square Nails for a Structured Finish',
        }
        
        def is_heading(line):
            if not line: return False
            if line in H2_EXACT or line in H3_EXACT: return True
            if line.endswith('?'): return True
            if re.match(r'^\d+\.\s+[A-Z]', line): return True
            return False

        while i < len(content_lines):
            line = content_lines[i]
            if not line:
                i += 1
                continue
                
            if line == 'Frequently Asked Questions':
                elements.append(('h2', line))
                in_faq = True
                i += 1
                continue
                
            if in_faq:
                m_faq = re.match(r'^\d+\.\s+(.+)', line)
                if m_faq:
                    elements.append(('h3', line))
                    i += 1
                    if i < len(content_lines) and content_lines[i]:
                        elements.append(('p', content_lines[i]))
                        i += 1
                    continue
                    
            # Check Table
            if line in TABLE_HEADERS:
                ncols = 4 if (line == 'Comparison Factor' and i + 3 < len(content_lines) and content_lines[i+3] == 'Square') else 3
                table_header = content_lines[i:i+ncols]
                table_rows = []
                i += ncols
                while i + ncols - 1 < len(content_lines):
                    row = content_lines[i:i+ncols]
                    c1 = row[0]
                    if not c1 or is_heading(c1) or c1.endswith(':') or len(c1.split()) > 10:
                        break
                    table_rows.append(row)
                    i += ncols
                elements.append(('table', (table_header, table_rows)))
                continue
                
            # Check List
            if line.endswith(':') and not is_heading(line):
                elements.append(('p', line))
                list_items = []
                i += 1
                while i < len(content_lines):
                    item = content_lines[i]
                    if not item or is_heading(item) or item in TABLE_HEADERS or item.endswith(':'):
                        break
                    # Check for summary sentence after list
                    is_summary = False
                    for starter in ['If your hair has experienced', 'Understanding the difference', 'A professional nail technician',
                                    'A short hair consultation', 'Your makeup artist can', 'Sharing reference images',
                                    'Consistent pre-event skincare', 'You can also combine', 'Always discuss your',
                                    'If you experience persistent', 'A gentle approach', 'Your skin type,',
                                    'Choosing a suitable', 'These are general']:
                        if item.startswith(starter):
                            is_summary = True
                            break
                    if is_summary:
                        break
                    list_items.append(item)
                    i += 1
                if list_items:
                    elements.append(('ul', list_items))
                continue
                
            # Check Heading
            if is_heading(line):
                if line in H3_EXACT or re.match(r'^\d+\.\s+', line):
                    elements.append(('h3', line))
                else:
                    elements.append(('h2', line))
                i += 1
                continue
                
            # Normal Paragraph
            elements.append(('p', line))
            i += 1
            
        blogs.append({
            'id': blog_id,
            'title': title,
            'seo_title': seo_title,
            'meta_desc': meta_desc,
            'keywords': keywords_str,
            'slug': slug,
            'date': date_str,
            'image': f"images/blog/{blog_id}.webp",
            'elements': elements
        })
        
    return blogs

def generate_html_content(elements):
    html_parts = []
    for el_type, val in elements:
        if el_type == 'h2':
            html_parts.append(f"                <h2>{val}</h2>")
        elif el_type == 'h3':
            html_parts.append(f"                <h3>{val}</h3>")
        elif el_type == 'p':
            html_parts.append(f"                <p>{val}</p>")
        elif el_type == 'ul':
            html_parts.append("                <ul>")
            for item in val:
                html_parts.append(f"                  <li>{item}</li>")
            html_parts.append("                </ul>")
        elif el_type == 'table':
            headers, rows = val
            html_parts.append('                <div class="table-responsive my-4">')
            html_parts.append('                  <table class="table table-bordered table-striped">')
            html_parts.append('                    <thead class="thead-dark">')
            html_parts.append('                      <tr>')
            for h in headers:
                html_parts.append(f'                        <th>{h}</th>')
            html_parts.append('                      </tr>')
            html_parts.append('                    </thead>')
            html_parts.append('                    <tbody>')
            for r in rows:
                html_parts.append('                      <tr>')
                for c in r:
                    html_parts.append(f'                        <td>{c}</td>')
                html_parts.append('                      </tr>')
            html_parts.append('                    </tbody>')
            html_parts.append('                  </table>')
            html_parts.append('                </div>')
    return '\n'.join(html_parts)

def main():
    workspace = '/Users/diwizon/Documents/Diwizon/Projects/frenyz-salon'
    blogs = parse_blogs(os.path.join(workspace, 'blogs.md'))
    print(f"Parsed {len(blogs)} blogs.")
    
    template_path = os.path.join(workspace, 'blogs/how-to-prepare-your-hair-before-a-professional-salon-appointment.html')
    with open(template_path, 'r', encoding='utf-8') as f:
        template = f.read()
        
    for idx, blog in enumerate(blogs):
        title = blog['title']
        seo_title = blog['seo_title']
        meta_desc = blog['meta_desc']
        keywords = blog['keywords']
        slug = blog['slug']
        date = blog['date']
        img_path = blog['image']
        
        if idx == 0:
            prev_html = "nail-art-designs-vadodara.html"
            prev_style = "display: inline-block"
        else:
            prev_html = f"{blogs[idx-1]['slug']}.html"
            prev_style = "display: inline-block"
            
        if idx == len(blogs) - 1:
            next_html = "#"
            next_style = "display: none"
        else:
            next_html = f"{blogs[idx+1]['slug']}.html"
            next_style = "display: inline-block"
            
        html_content = generate_html_content(blog['elements'])
        
        page_html = template
        page_html = re.sub(
            r'<meta\s+content=".*?"\s+name="description"\s*/>',
            f'<meta content="{meta_desc}" name="description" />',
            page_html
        )
        page_html = re.sub(
            r'<meta\s+content=".*?"\s+name="keywords"\s*/>',
            f'<meta content="{keywords}" name="keywords" />',
            page_html
        )
        page_html = re.sub(
            r'<meta\s+content=".*?"\s+property="og:title"\s*/>',
            f'<meta content="{seo_title}" property="og:title" />',
            page_html
        )
        page_html = re.sub(
            r'<title>\s*.*?\s*</title>',
            f'<title>\n      {seo_title} – Frenyz Salon\n    </title>',
            page_html,
            flags=re.DOTALL
        )
        
        breadcrumb_regex = r'(<li><a href="\.\./blog\.html">Blog</a></li>\s*<li><i class="fa-solid fa-arrow-right-long"></i></li>\s*<li>\s*)(.*?)(\s*</li>)'
        page_html = re.sub(breadcrumb_regex, rf'\1{title}\3', page_html, flags=re.DOTALL)
        
        img_regex = r'<img\s+alt=".*?"\s+class="img-blog-fluid"\s+id="blog-image"\s+src="\.\./images/blog/\d+\.webp"\s*/>'
        new_img_tag = f'<img alt="{title}" class="img-blog-fluid" id="blog-image" src="../{img_path}" />'
        page_html = re.sub(img_regex, new_img_tag, page_html)
        
        date_regex = r'<span id="blog-date">.*?</span>'
        new_date_tag = f'<span id="blog-date">{date}</span>'
        page_html = re.sub(date_regex, new_date_tag, page_html)
        
        title_h1_regex = r'<h1>\s*How to Prepare Your Hair Before a Professional Salon\s*Appointment\s*</h1>'
        page_html = re.sub(title_h1_regex, f'<h1>{title}</h1>', page_html)
        
        start_marker = f'<h1>{title}</h1>'
        end_marker = '<div\n                  class="d-flex justify-content-between align-items-center flex-wrap mt-4"'
        if end_marker not in page_html:
            end_marker = '<div class="d-flex justify-content-between align-items-center flex-wrap mt-4"'
            
        start_idx = page_html.find(start_marker)
        end_idx = page_html.find(end_marker)
        
        if start_idx != -1 and end_idx != -1:
            before_content = page_html[:start_idx + len(start_marker)]
            after_content = page_html[end_idx:]
            page_html = before_content + "\n" + html_content + "\n                " + after_content
        else:
            print(f"Error: content markers not found for blog {blog['id']}")
            
        page_html = re.sub(
            r'href=".*?"\s+id="btn-prev"\s+style=".*?"',
            f'href="{prev_html}" id="btn-prev" style="{prev_style}"',
            page_html
        )
        page_html = re.sub(
            r'href=".*?"\s+id="btn-next"\s+style=".*?"',
            f'href="{next_html}" id="btn-next" style="{next_style}"',
            page_html
        )
        
        dest_path = os.path.join(workspace, f'blogs/{slug}.html')
        with open(dest_path, 'w', encoding='utf-8') as f:
            f.write(page_html)
        print(f"Generated blogs/{slug}.html")
        
    # Update Blog 140 Next button to point to Blog 141
    blog140_path = os.path.join(workspace, 'blogs/nail-art-designs-vadodara.html')
    with open(blog140_path, 'r', encoding='utf-8') as f:
        blog140_html = f.read()
    blog140_html = re.sub(
        r'href=".*?"\s+id="btn-next"\s+style=".*?"',
        f'href="{blogs[0]["slug"]}.html" id="btn-next" style="display: inline-block"',
        blog140_html
    )
    with open(blog140_path, 'w', encoding='utf-8') as f:
        f.write(blog140_html)
    print("Updated Blog 140 Next button to point to Blog 141")
    
    # Generate grid cards HTML for blog.html
    grid_cards = []
    for blog in reversed(blogs):
        title = blog['title']
        slug = blog['slug']
        date = blog['date']
        img_path = blog['image']
        comment_date = date.split(',')[0].strip()
        
        card_html = f"""          <!-- {comment_date} -->
          <div class="col-lg-4 col-md-6 col-sm-12">
            <div class="blog-col">
              <div class="blog-img">
                <a
                  href="blogs/{slug}.html"
                >
                  <img
                    src="./{img_path}"
                    alt="{title}"
                    class="img-fluid"
                  />
                </a>
              </div>
              <div class="blog-content">
                <div class="blog-infobar">
                  <ul>
                    <li>
                      <a href="#"
                        ><i class="fa-solid fa-calendar-days"></i> {date}</a
                      >
                    </li>
                  </ul>
                </div>
                <h4>
                  <a
                    href="blogs/{slug}.html"
                    >{title}</a
                  >
                </h4>
                <div class="blog-btn">
                  <a
                    class="btn btn-primary theme-btn"
                    href="blogs/{slug}.html"
                    role="button"
                    >read more</a
                  >
                </div>
              </div>
            </div>
          </div>"""
        grid_cards.append(card_html)
        
    grid_content = '\n'.join(grid_cards)
    
    blog_html_path = os.path.join(workspace, 'blog.html')
    with open(blog_html_path, 'r', encoding='utf-8') as f:
        blog_html = f.read()
        
    if '<!-- 29 Dec -->' not in blog_html:
        target_str = '<div class="row" id="blog-grid">'
        grid_pos = blog_html.find(target_str)
        if grid_pos != -1:
            insert_pos = grid_pos + len(target_str)
            updated_blog_html = blog_html[:insert_pos] + "\n" + grid_content + blog_html[insert_pos:]
            with open(blog_html_path, 'w', encoding='utf-8') as f:
                f.write(updated_blog_html)
            print("Updated blog.html with December blogs 141-150")
        else:
            print("Error: Could not find blog-grid div in blog.html")
    else:
        print("blog.html already contains December blogs cards.")

if __name__ == '__main__':
    main()
