import tkinter as tk
from tkinter import messagebox
from tkinter.simpledialog import askstring
from tkinter.ttk import Button
from tkinter.filedialog import askopenfilename
from PIL import Image, ImageTk, ImageDraw, ImageFont

def upload_image_and_watermark(width: int, height: int):
    global canvas

    img_path = askopenfilename(title="Select an Image", filetypes=[("Image Files", "*.png;*.jpg;*.jpeg")])
    im = Image.open(img_path)
    img_width, img_height = im.size
    
    if img_width > width or img_height > height:
        messagebox.showinfo("Warning", "Image is too large to fit in the canvas. it will be resized to fit.")
        im = im.resize((width, height), Image.Resampling.LANCZOS)
    
    im = im.convert("RGBA")
        
    watemark_txt = askstring("Watermark", "Enter watermark text:")
    
    while not watemark_txt:
        messagebox.showwarning("Input", "Watermark text cannot be empty")
        watemark_txt = askstring("Watermark", "Enter watermark text:")
    
    img = ImageTk.PhotoImage(im)
    canvas.img = img # type: ignore
    canvas.create_image(width//2, height//2, image=img, anchor=tk.CENTER)
    
    txt = Image.new("RGBA", im.size, (255, 255, 255, 0))
    
    fnt = ImageFont.truetype("arial.ttf", 60)
    
    txt_image = ImageDraw.Draw(txt)
    
    _, _, w, h = txt_image.textbbox((0, 0), watemark_txt, font=fnt)
    
    txt_image.text(((width-w)/ 2, (height-h) / 2), watemark_txt, font=fnt, fill=(255, 255, 255, 255))
    
    out = Image.alpha_composite(im, txt)
    
    out_img = ImageTk.PhotoImage(out)
    canvas.out_img = out_img # type: ignore
    canvas.create_image(width//2, height//2, image=out_img, anchor=tk.CENTER)

def main():
    window = tk.Tk()
    
    window.title("Watermark Application")
    window.geometry("1920x1080")
    
    global canvas
    canvas = tk.Canvas(window, width=720, height=480, bg="white")
    canvas.pack()
    
    btn = Button(window, text="Upload Image", command=lambda: upload_image_and_watermark(720, 480))
    btn.pack()
    
    window.mainloop()
    

if __name__ == "__main__":
    main()