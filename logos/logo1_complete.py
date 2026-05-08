import svgwrite
import cairosvg
import os
OUTPUT_DIR = "output"
os.makedirs(OUTPUT_DIR, exist_ok=True)
def save_svg(dwg, name):
    dwg.saveas(os.path.join(OUTPUT_DIR, name))
def svg_to_png(svg, png, w, h):
    cairosvg.svg2png(url=os.path.join(OUTPUT_DIR, svg),
                     write_to=os.path.join(OUTPUT_DIR, png),
                     output_width=w, output_height=h)
# Horizontal variant
dwg = svgwrite.Drawing(size=("2000px", "500px"))
dwg.add(dwg.rect(insert=(0,0), size=("2000","500"), fill="#ffffff"))
shield = dwg.polygon(points=[(200,100),(200,400),(1000,450),(1800,400),(1800,100),(1000,50)],
                     fill="#2E86C1", stroke="#1B4F72", stroke_width=5)
dwg.add(shield)
dwg.add(dwg.text("MS CLEAN", insert=(1000,250), text_anchor="middle", fill="#FFFFFF",
                 font_size="80", font_family="Arial", font_weight="bold"))
dwg.add(dwg.text("Limpezas Profissionais", insert=(1000,320), text_anchor="middle", fill="#E8F8F5",
                 font_size="40", font_family="Arial"))
brush = dwg.path(d="M 950 150 L 1050 150 L 1050 200 L 950 200 Z", fill="#F4D03F")
dwg.add(brush)
brush_handle = dwg.path(d="M 1000 150 L 1000 100 L 980 100 L 980 120 Z", fill="#D68910")
dwg.add(brush_handle)
save_svg(dwg, "logo1_horizontal.svg")
svg_to_png("logo1_horizontal.svg", "logo1_horizontal.png", 2000, 500)
print("Logo 1 horizontal created")
# Vertical variant
dwg = svgwrite.Drawing(size=("500px", "2000px"))
dwg.add(dwg.rect(insert=(0,0), size=("500","2000"), fill="#ffffff"))
shield = dwg.polygon(points=[(250,100),(250,1800),(100,1850),(400,1850),(250,1800),(250,100)],
                     fill="#2E86C1", stroke="#1B4F72", stroke_width=5)
dwg.add(shield)
dwg.add(dwg.text("MS CLEAN", insert=(250,950), text_anchor="middle", fill="#FFFFFF",
                 font_size="80", font_family="Arial", font_weight="bold", writing_mode="tb"))
dwg.add(dwg.text("Limpezas Profissionais", insert=(250,1100), text_anchor="middle", fill="#E8F8F5",
                 font_size="40", font_family="Arial", writing_mode="tb"))
brush = dwg.path(d="M 200 300 L 300 300 L 300 350 L 200 350 Z", fill="#F4D03F")
dwg.add(brush)
save_svg(dwg, "logo1_vertical.svg")
svg_to_png("logo1_vertical.svg", "logo1_vertical.png", 500, 2000)
print("Logo 1 vertical created")
# Icon variant
dwg = svgwrite.Drawing(size=("1024px", "1024px"))
dwg.add(dwg.rect(insert=(0,0), size=("1024","1024"), fill="#ffffff"))
shield = dwg.polygon(points=[(512,100),(512,924),(200,974),(824,974),(512,924),(512,100)],
                     fill="#2E86C1", stroke="#1B4F72", stroke_width=10)
dwg.add(shield)
brush = dwg.path(d="M 462 400 L 562 400 L 562 500 L 462 500 Z", fill="#F4D03F")
dwg.add(brush)
brush_handle = dwg.path(d="M 512 400 L 512 300 L 492 300 L 492 320 Z", fill="#D68910")
dwg.add(brush_handle)
dwg.add(dwg.text("MS", insert=(512,700), text_anchor="middle", fill="#FFFFFF",
                 font_size="120", font_family="Arial", font_weight="bold"))
dwg.add(dwg.text("CLEAN", insert=(512,800), text_anchor="middle", fill="#E8F8F5",
                 font_size="80", font_family="Arial"))
save_svg(dwg, "logo1_icon.svg")
svg_to_png("logo1_icon.svg", "logo1_icon.png", 1024, 1024)
print("Logo 1 icon created")
