import cv2
from colorama import Fore

print(f'{Fore.BLUE}Welcome to this application where you can resize and change image colors.')
image_name = input(f'{Fore.YELLOW}Enter the image name. Please include the directory if not in this folder:\n')
print(f'{Fore.MAGENTA}Press f to save, g to toggle greyscale, s to resize to small, m to resize to medium, l to resize to large, and any other key to exit.')
image = cv2.imread(image_name)
if image is None:
    print(f'{Fore.RED}Error: Could not load image. Please check the path and try again.')
    exit()
height, width = image.shape[:2]
while True:
    cv2.imshow('Image', image)
    is_grayscale=False
    key = cv2.waitKey(0)
    if key==ord('g'):
        image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        print(f'{Fore.LIGHTBLACK_EX}Toggled grayscale.')
    elif key==ord('c'):    
        image = cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)
        print(f'{Fore.WHITE}Color enabled')
    elif key==ord('s'):
        image = cv2.resize(image, (width//2,height//2))
        print(f'{Fore.LIGHTBLUE_EX}Resized to small: {image.shape[1]}x{image.shape[0]}')
    elif key==ord('m'):
        image=cv2.resize(image,(width,height))
        print(f'{Fore.LIGHTBLUE_EX}Resized to medium: {image.shape[1]}x{image.shape[0]}')
    elif key==ord('l'):
        image=cv2.resize(image, (width * 2, height * 2))
        print(f'{Fore.LIGHTBLUE_EX}Resized to large: {image.shape[1]}x{image.shape[0]}')
    elif key==ord('f'):
        save_name=input(f'{Fore.CYAN}Enter filename to save the image (e.g., output.jpg):\n')
        success=cv2.imwrite(save_name, image)
        if success:
            print(f'{Fore.GREEN}Image saved successfully as {save_name}')
        else:
            print(f'{Fore.RED}Failed to save image.')
    else:
        print(f'{Fore.RED}Unassigned key. Exiting...')
        break

