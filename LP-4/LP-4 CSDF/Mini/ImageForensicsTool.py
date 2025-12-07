import tkinter as tk
from tkinter import filedialog, scrolledtext, messagebox
from PIL import Image, ImageTk, ImageChops, ImageEnhance
import piexif
import io

# ===================================================================
# ==                 CORE FORENSIC FUNCTIONS                       ==
# ===================================================================

def get_metadata(image_path):
    """Extracts and formats EXIF metadata from an image."""
    try:
        exif_dict = piexif.load(image_path)
        metadata = ""
        # Iterate through the different sections of the EXIF data
        for ifd in ("0th", "Exif", "GPS", "1st"):
            for tag in exif_dict[ifd]:
                tag_name = piexif.TAGS[ifd][tag]["name"]
                tag_value = exif_dict[ifd][tag]
                
                # Decode bytes to a readable string, otherwise keep as is
                if isinstance(tag_value, bytes):
                    try:
                        # Strip null characters that can mess up the display
                        tag_value = tag_value.decode(errors='ignore').strip('\x00')
                    except Exception:
                        pass  # Keep as bytes if decoding fails
                
                metadata += f"{tag_name}: {tag_value}\n"
                
        return metadata if metadata else "No EXIF data found."
    except Exception:
        return "Could not read metadata. The file may not be a JPEG or contains no EXIF data."

def perform_ela(image_path, quality=90, scale=15):
    """Performs Error Level Analysis on an image."""
    try:
        original_image = Image.open(image_path).convert('RGB')

        # Re-save the image to a memory buffer at a specific quality
        buffer = io.BytesIO()
        original_image.save(buffer, format='JPEG', quality=quality)
        buffer.seek(0)
        resaved_image = Image.open(buffer)

        # Calculate the difference between the original and re-saved image
        ela_image = ImageChops.difference(original_image, resaved_image)
        
        # Enhance the ELA image to make differences more visible
        extrema = ela_image.getextrema()
        max_diff = max([ex[1] for ex in extrema]) if extrema else 0
        if max_diff == 0: max_diff = 1 # Avoid division by zero
        
        # Scale the brightness of the difference image
        enhancer = ImageEnhance.Brightness(ela_image)
        ela_image = enhancer.enhance(scale)

        return ela_image
    except Exception as e:
        messagebox.showerror("ELA Error", f"Could not perform ELA: {e}\n\nThe image might not be in a compatible format (like JPEG).")
        return None

# ===================================================================
# ==              GRAPHICAL USER INTERFACE (GUI)                   ==
# ===================================================================

class ForensicsApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Image ForensiTool")
        self.root.geometry("700x500")

        self.file_path = None
        self.original_img_tk = None
        self.ela_img_tk = None

        # --- Create Frames ---
        top_frame = tk.Frame(root, pady=10)
        top_frame.pack()
        
        main_frame = tk.Frame(root, padx=10, pady=10)
        main_frame.pack(fill=tk.BOTH, expand=True)

        self.image_frame = tk.Frame(main_frame)
        self.image_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        text_frame = tk.Frame(main_frame)
        text_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # --- Create Widgets ---
        self.load_btn = tk.Button(top_frame, text="Load Image", command=self.load_image)
        self.metadata_btn = tk.Button(top_frame, text="Analyze Metadata", command=self.analyze_metadata)
        self.ela_btn = tk.Button(top_frame, text="Perform ELA", command=self.analyze_ela)

        self.original_img_label = tk.Label(self.image_frame, text="Original Image", compound="top")
        self.ela_img_label = tk.Label(self.image_frame, text="ELA Result", compound="top")
        
        self.metadata_display = scrolledtext.ScrolledText(text_frame, wrap=tk.WORD, font=("Arial", 10))

        # --- Layout Widgets ---
        self.load_btn.pack(side=tk.LEFT, padx=10)
        self.metadata_btn.pack(side=tk.LEFT, padx=10)
        self.ela_btn.pack(side=tk.LEFT, padx=10)
        
        self.original_img_label.pack(pady=5)
        self.ela_img_label.pack(pady=5)
        self.metadata_display.pack(fill=tk.BOTH, expand=True)

    def load_image(self):
        self.file_path = filedialog.askopenfilename(
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.tiff")]
        )
        if not self.file_path:
            return

        # Clear previous results
        self.clear_results()

        # Display original image
        img = Image.open(self.file_path)
        img.thumbnail((450, 450))
        self.original_img_tk = ImageTk.PhotoImage(img)
        self.original_img_label.config(image=self.original_img_tk)

    def analyze_metadata(self):
        if not self.file_path:
            messagebox.showwarning("Warning", "Please load an image first.")
            return
        
        metadata = get_metadata(self.file_path)
        self.metadata_display.delete('1.0', tk.END)
        self.metadata_display.insert(tk.END, "--- EXIF Metadata ---\n\n" + metadata)

    def analyze_ela(self):
        if not self.file_path:
            messagebox.showwarning("Warning", "Please load an image first.")
            return

        ela_image = perform_ela(self.file_path)
        if ela_image:
            ela_image.thumbnail((450, 450))
            self.ela_img_tk = ImageTk.PhotoImage(ela_image)
            self.ela_img_label.config(image=self.ela_img_tk)
            
            self.metadata_display.delete('1.0', tk.END)
            self.metadata_display.insert(tk.END, "--- ELA Analysis ---\n\nHigher brightness areas suggest a different JPEG compression level, which can indicate manipulation. Uniformly dark results suggest a consistent compression history.")
            
    def clear_results(self):
        self.metadata_display.delete('1.0', tk.END)
        self.original_img_label.config(image='')
        self.ela_img_label.config(image='')
        self.original_img_tk = None
        self.ela_img_tk = None

# ===================================================================
# ==                    APPLICATION STARTUP                        ==
# ===================================================================

if __name__ == "__main__":
    root = tk.Tk()
    app = ForensicsApp(root)
    root.mainloop()