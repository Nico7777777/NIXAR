from PIL import Image, ImageDraw, ImageFont
import pypickle
import numpy as np
import cv2
import sys
import os

# Canvas dimensions
fontsize = 28
txt = "你好老师"
font = ImageFont.truetype("opentype/noto/NotoSansCJK-Regular.ttc", fontsize)
dummy_img = Image.new("RGBA", (1, 1))
dummy_draw = ImageDraw.Draw(dummy_img)

np.set_printoptions(threshold=sys.maxsize)

def main(c: chr, i: int):
    global save_dir
    # Create a fresh white image and draw context for each character
    os.makedirs(os.path.join(save_dir, f"{i}"))

    # Get the bounding box of the text to calculate its size
    bbox = dummy_draw.textbbox((0, 0), c, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    print(f"\ttext_width: {text_width}\n\ttext_height: {text_height}")


    # Calculate coordinates to center the text
    width = max(28, text_width) # optional plus padding
    height = max(28, text_height) # optional plus padding
    image = Image.new("RGBA", (width, height), (255, 255, 255))
    draw = ImageDraw.Draw(image)
    print(f"\twidth: {width}\n\theight: {height}")

    x = - bbox[0]
    y = - bbox[1]
    # Draw the text at the centered coordinates
    draw.text((x, y), c, (0, 0, 0), font=font)
    print(f"\tx: {x}\n\ty: {y}")
    print(image)
    black_white_img = image.convert("1")
    img_np = np.array(black_white_img)
    print(img_np.shape)
    fp = os.path.join(save_dir, f"{i}", f"{i}.pkl")
    with open(fp, "w+"):
        pypickle.save(fp, img_np)
    
    # Save the individual character image
    image.save(os.path.join(save_dir, f"{i}", f"{i}_Grayscale.png"))
    black_white_img.save(os.path.join(save_dir, f"{i}", f"{i}_BLACK_WHITE.png"))

if __name__ == "__main__":
    global save_dir
    if len(sys.argv) < 2:
        raise Exception("Not enough parameters!")
    
    save_dir = sys.argv[1]
    if not os.path.isdir(save_dir):
        os.mkdir(save_dir)
    for i, c in enumerate(txt):
        main(c, i)