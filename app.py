from flask import Flask, render_template, request, send_file
from PIL import Image, ImageDraw, ImageFont
import os

app = Flask(__name__)
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    image = request.files.get("image")
    top_text = request.form.get("top_text", "")
    bottom_text = request.form.get("bottom_text", "")
    if not image:
        return "No image uploaded", 400

    try:
        img = Image.open(image).convert("RGB")
        draw = ImageDraw.Draw(img)
        try:
            font = ImageFont.truetype("arial.ttf", 120)
        except:
            font = ImageFont.load_default()

        def draw_text_with_outline(draw, text, position, font, fill="white", outline="black", outline_width=3):
            x, y = position
            for dx in range(-outline_width, outline_width+1):
                for dy in range(-outline_width, outline_width+1):
                    if dx != 0 or dy != 0:
                        draw.text((x+dx, y+dy), text, font=font, fill=outline)
            draw.text(position, text, font=font, fill=fill)

        w, h = img.size
        bbox_top = draw.textbbox((0,0), top_text, font=font)
        top_w = bbox_top[2] - bbox_top[0]
        top_x = (w - top_w) / 2
        draw_text_with_outline(draw, top_text, (top_x, 10), font)

        bbox_bottom = draw.textbbox((0,0), bottom_text, font=font)
        bottom_w = bbox_bottom[2] - bbox_bottom[0]
        bottom_h = bbox_bottom[3] - bbox_bottom[1]
        bottom_x = (w - bottom_w) / 2
        draw_text_with_outline(draw, bottom_text, (bottom_x, h - bottom_h - 10), font)
        os.makedirs("static/memes", exist_ok=True)
        output_path = "static/memes/generated_meme.jpg"
        img.save(output_path)

        return send_file(output_path, mimetype='image/jpeg')

    except Exception as e:
        print("Error generating meme:", e)
        return "Internal Server Error: " + str(e), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
