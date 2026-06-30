from PIL import ImageOps

def pad_to_square(image, fill_colour=(0,0,0)):
        width, height = image.size
        if width == height:
            return image
        
        if width > height:
            diff = width - height

            top = diff // 2
            bottom=diff-top

            padding=(0,top,0,bottom)
        else:
            diff = height - width
            left = diff // 2
            right = diff - left
            padding=(left,0,right,0)
        
        return ImageOps.expand(image, border=padding, fill=fill_colour)