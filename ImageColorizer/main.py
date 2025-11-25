import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import cv2
from PIL import Image

class ImageColorizer:
    def __init__(self, path):
        self.path = path

    def load(self):
        return plt.imread(self.path)

    def to_black_and_white(self, image):
        return image[:, :, :3].mean(axis=2)

    def half_pixel(self):
        im = Image.open(self.path)
        img = im.load()

        xs, ys = im.size
        for x in range(xs):
            for y in range(ys):
                r, g, b = img[x, y][:3]
                gray = (r + g + b) // 3
                img[x, y] = (gray, gray, gray)
        im.show()

    def to_color(self, image_bw):
        return cv2.cvtColor(image_bw, cv2.COLOR_GRAY2BGR)


def generate_colormap(image_path):
    im = Image.open(image_path).convert('RGB')
    img_array = np.array(im)

    pixels = img_array.reshape(-1, 3)
    unique_colors = np.unique(pixels, axis=0)

    luminosity = 0.299 * unique_colors[:, 0] + 0.587 * unique_colors[:, 1] + 0.114 * unique_colors[:, 2]
    sorted_indices = np.argsort(luminosity)
    sorted_colors = unique_colors[sorted_indices]

    colors_normalized = sorted_colors / 255.0

    n_colors = len(colors_normalized)
    cmap = mcolors.LinearSegmentedColormap.from_list('WinnieColor', colors_normalized, N=n_colors)

    return cmap, n_colors


def colorize_image(source_color_image, grayscale_image_path, output_path):
    cmap, n_colors = generate_colormap(source_color_image)

    img_gray = cv2.imread(grayscale_image_path, cv2.IMREAD_GRAYSCALE)

    img_normalized = img_gray / 255.0

    img_colored = cmap(img_normalized)

    img_colored_rgb = (img_colored[:, :, :3] * 255).astype('uint8')

    plt.imsave(output_path, img_colored_rgb)
    print(f"Image colorisée sauvegardée dans {output_path}")
    print(f"Nombre de couleurs utilisées: {n_colors}")

    return img_colored_rgb


if __name__ == "__main__":
    colorize_image(
        source_color_image='images/winnie.webp',
        grayscale_image_path='output_image.png',
        output_path='output_image_colored.png'
    )