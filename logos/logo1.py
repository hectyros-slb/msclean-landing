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
# Horizontal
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
save_svg(dwg, "logo1_horizontal.svg")
svg_to_png("logo1_horizontal.svg", "logo1_horizontal.png", 2000, 500)
print("Logo 1 horizontal created")
