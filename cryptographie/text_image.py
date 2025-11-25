from PIL import Image
import cv2
import numpy as np


LEN_SIZE = 32

def get_image(path):
  im = Image.open(path)
  cv2.imshow('before:', cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR))
  cv2.waitKey(0)
  return im

def get_binary_pixels(img):
  w,h = img.size
  pixels_bin = []
  for y in range(h):
    for x in range(w):
      r,g,b = img.getpixel([x,y])
      pixels_bin.append([bin(r).lstrip('0b').zfill(8), bin(g).lstrip('0b').zfill(8), bin(b).lstrip('0b').zfill(8)])
  return w, h, pixels_bin  



def encode_text(path):
  im = get_image(path)

  message = input('Input: ') or 'Test cryptage'

  ascii_message = [ord(l) for l in message]
  binary_message = [bin(a).lstrip('0b').zfill(8) for a in ascii_message]
  message_len_string = bin(len(binary_message)).lstrip('0b').zfill(LEN_SIZE)
  
  w, h, pixels_bin = get_binary_pixels(im)

  # Convertir le message binaire en une seule chaîne de bits
  binary_string = ''.join(binary_message)
  full_message = message_len_string + binary_string

  bit_index = 0

  for pixel in pixels_bin:
    for j in range(len(pixel)):
      if bit_index < len(full_message):
        binary_arr = list(pixel[j])
        binary_arr[-1] = full_message[bit_index]
        pixel[j] = ''.join(binary_arr)
        bit_index += 1
      else:
        break
    if bit_index >= len(full_message):
      break


  pixel_index = 0
  for y in range(h):
    for x in range(w):
      r, g, b = [int(pixels_bin[pixel_index][i], 2) for i in range(3)]
      im.putpixel([x,y], (r, g, b))
      pixel_index += 1

  cv2.imwrite('output_image.png', cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR))
  cv2.imshow('after', cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR))
  cv2.waitKey(0)
  cv2.destroyAllWindows()


def decode_text(path):
    im = get_image(path)
    w, h, pixels_bin = get_binary_pixels(im)
    msg_len_bin = ''
    bit_index = 0

    # Lire les 32 premiers bits pour obtenir la longueur du message
    for pixel in pixels_bin:
        for binary in pixel:
            msg_len_bin += binary[-1]
            bit_index += 1
            if bit_index >= LEN_SIZE:
                break
        if bit_index >= LEN_SIZE:
            break

    message_length = int(msg_len_bin, 2)
    print("Longueur du message :", message_length)

    msg_bits_needed = message_length * 8
    message_bin = ''

    # Continuer la lecture depuis où on s'est arrêté
    for pixel in pixels_bin:
        for binary in pixel:
            if bit_index < LEN_SIZE:
                bit_index += 1
                continue

            message_bin += binary[-1]
            bit_index += 1

            if len(message_bin) >= msg_bits_needed:
                break
        if len(message_bin) >= msg_bits_needed:
            break

    decoded_message = ''.join(
        chr(int(message_bin[i:i+8], 2))
        for i in range(0, len(message_bin), 8)
    )

    print("Message décodé :", decoded_message)
    return decoded_message



encode_text('galaxy.jpg')
decode_text('output_image.png')