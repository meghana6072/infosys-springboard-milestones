import cv2

def pencil_sketch(img_path, save_path=None):
    # Read the image
    img = cv2.imread(img_path)
    if img is None:
        print("Error: Image not found or cannot be opened.")
        return

    # Convert image to grayscale
    gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Invert the grayscale image
    inv_gray = 255 - gray_img

    # Apply Gaussian blur to the inverted image
    blur_img = cv2.GaussianBlur(inv_gray, (21, 21), sigmaX=0, sigmaY=0)

    # Invert the blurred image
    inv_blur = 255 - blur_img

    # Create the pencil sketch image
    sketch_img = cv2.divide(gray_img, inv_blur, scale=256.0)

    # Display the original and sketch images
    cv2.imshow("Original Image", img)
    cv2.imshow("Pencil Sketch", sketch_img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    # Save the sketch if save_path is specified
    if save_path:
        cv2.imwrite(save_path, sketch_img)
        print(f"Pencil sketch saved at {save_path}")

if __name__ == "__main__":
    # Example usage: change 'input.jpg' and 'sketch.png' as needed
    pencil_sketch('input.jpg', 'sketch.png')
