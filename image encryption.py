from PIL import Image

def encrypt_decrypt_image(input_path, output_path, key):
    # Open image and ensure RGBA
    img = Image.open(input_path).convert("RGBA")
    pixels = img.load()

    # Apply XOR to each pixel
    for x in range(img.width):
        for y in range(img.height):
            r, g, b, a = pixels[x, y]
            pixels[x, y] = (r ^ key, g ^ key, b ^ key, a)

    # Add .png if no extension
    if not output_path.lower().endswith(('.png', '.jpg', '.jpeg')):
        output_path += ".png"

    img.save(output_path)
    print(f"✅ Process complete! Saved at: {output_path}\n")


if __name__ == "__main__":
    print("🔒 IMAGE ENCRYPTION / DECRYPTION TOOL 🔓\n")

    while True:
        try:
            # Input image path
            input_path = input("Enter the full path of the input image: ").strip('"')
            # Output image path
            output_path = input("Enter the full path where you want to save the output image: ").strip('"')
            # Encryption key
            key = int(input("Enter encryption key (0–255): "))
            if not (0 <= key <= 255):
                print("❌ Invalid key! Must be between 0 and 255.\n")
                continue
            # Mode selection
            mode = input("Type 'E' to Encrypt or 'D' to Decrypt: ").upper()
            if mode not in ['E', 'D']:
                print("❌ Invalid mode! Choose 'E' or 'D'.\n")
                continue

            # Perform encryption/decryption
            encrypt_decrypt_image(input_path, output_path, key)

            # Ask if user wants to continue
            choice = input("Do you want to process another image? (Y/N): ").upper()
            if choice != 'Y':
                print("Exiting program. Goodbye!")
                break  # Exit the loop

        except FileNotFoundError:
            print("❌ File not found! Check the input path.\n")
        except ValueError:
            print("❌ Invalid input! Please enter correct numbers.\n")
        except Exception as e:
            print(f"❌ An error occurred: {e}\n")