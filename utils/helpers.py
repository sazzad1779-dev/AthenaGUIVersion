import os,sys
from PIL import Image, ImageSequence, ImageDraw, ImageOps
import customtkinter as ctk
from config import ICONS

def get_base_path():
    if getattr(sys, 'frozen', False) and hasattr(sys, '_MEIPASS'):

        return sys._MEIPASS
    else:

        return os.path.dirname(os.path.abspath(__file__))




def get_path(filename):
    base_path = get_base_path()
    if getattr(sys, 'frozen', False) and hasattr(sys, '_MEIPASS'):
        return os.path.join(base_path, filename)
    else:
        return os.path.join(base_path, "..", filename)
    


def get_asset_path(filename):

    base_path = get_base_path()
    if getattr(sys, 'frozen', False) and hasattr(sys, '_MEIPASS'):
        return os.path.join(base_path, "assets", filename)
    else:
        return os.path.join(base_path, "..", "assets", filename)


def get_media_path(filename):
    base_path = get_base_path()
    if getattr(sys, 'frozen', False) and hasattr(sys, '_MEIPASS'):
        return os.path.join(base_path, "media", filename)
    else:
        return os.path.join(base_path, "..", "media", filename)

def load_icon(path, size=24):
    return Image.open(get_asset_path(path)).resize((size, size), Image.LANCZOS)

def make_smooth_circle(image, output_size):

    high_res_size = (output_size * 3, output_size * 3)
    image = image.resize(high_res_size, Image.LANCZOS)


    mask = Image.new('L', high_res_size, 0)
    draw = ImageDraw.Draw(mask)
    draw.ellipse((0, 0, high_res_size[0], high_res_size[1]), fill=255)


    circular_image = ImageOps.fit(image, high_res_size, centering=(0.5, 0.5))
    circular_image.putalpha(mask) 


    final_image = circular_image.resize((output_size, output_size), Image.LANCZOS)

    return final_image

def load_icon_ld(icon_name, Image_size=24, ctkImage_size=24, profile=False, circular=False):
    img_path = 'user.jpg'
    if profile and os.path.exists(get_media_path(img_path)):
        light_image = Image.open(get_media_path(img_path)).resize((Image_size, Image_size), Image.LANCZOS)
        dark_image = Image.open(get_media_path(img_path)).resize((Image_size, Image_size), Image.LANCZOS)
    else:
        light_img_path = ICONS[icon_name]["light"]
        dark_img_path = ICONS[icon_name]["dark"]
        
        light_image = Image.open(get_asset_path(light_img_path)).resize((Image_size, Image_size), Image.LANCZOS)
        dark_image = Image.open(get_asset_path(dark_img_path)).resize((Image_size, Image_size), Image.LANCZOS)



    if circular:
        light_image = make_smooth_circle(light_image, Image_size)
        dark_image = make_smooth_circle(dark_image, Image_size)

    return ctk.CTkImage(light_image=light_image, dark_image=dark_image, size=(ctkImage_size, ctkImage_size))

class AnimatedGIF:
    def __init__(self, gif_path, gif_size=(24, 24)):
        self.frames = []
        self.gif_path = gif_path
        self.gif_size = gif_size
        self.load_gif()
        self.frame_index = 0

    def load_gif(self):
        gif = Image.open(self.gif_path)
        for frame in ImageSequence.Iterator(gif):
            frame = frame.resize(self.gif_size, Image.LANCZOS)  
            self.frames.append(ctk.CTkImage(light_image=frame))

    def get_next_frame(self):
        frame = self.frames[self.frame_index]
        self.frame_index = (self.frame_index + 1) % len(self.frames)
        return frame

    def reset(self):
        self.frame_index = 0  # Reset the frame index when deselected