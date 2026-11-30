# 📸 ImageCleaner: 100% Commercially Usable Image Cleaning Python Script v1.4.0

<img src="Promo/ImageCleaner Cover.png" />

A lightweight, local Python script designed to strip all embedded metadata headers, EXIF tags, creation data, and ComfyUI workflow JSON schemas from your image files. 

This tool isolates the raw pixel grid data to generate brand-new, unlinked image duplicates. It is perfect for preparing production datasets or safeguarding proprietary workflows before publishing media online.

---

## 🛠️ Features

* **Complete Metadata Isolation:** Drops embedded generation text, node graphs, and workflows.
* **Lossless PNG Processing:** Retains perfect visual fidelity without adding compression artifacts.
* **Safe Output Directory:** Automatically deposits cleaned images into a sub-folder to prevent overwriting your original files.
* **Multi-Format Support:** Processes `.png`, `.jpg`, `.jpeg`, and `.webp` files seamlessly.

---

## 🧼 How to Use

### 1. Prerequisites
Ensure you have Python installed on your system. You will need the **Pillow** image processing library. Install it via your terminal or command prompt:

```bash
pip install Pillow
```

### 2. Setup
1. Copy the `imagecleaner.py` script file.
2. Paste it directly into the folder containing the images you want to clean.

### 3. Execution
Double-click the script or open your terminal, navigate to that directory, and run the script using this command:

```bash
python imagecleaner.py
```

### 4. Output
The script will read all compatible images in its current directory. It creates a brand-new sub-folder named `cleaned_images` right next to the script and saves the scrubbed assets there. Your original source files remain completely untouched.

---

## ⚖️ License & Commercial Rights

This utility is 100% open-source under the [**MIT License**](LICENSE).

**Image Ownership:** As a local tool, you retain full ownership, copyright, and commercial rights over all processed, cleaned, and generated outputs.

## 🚀 Take Your Enterprise Production to the Next Level

**Superklok Labs** builds automated, hyper-scalable AI generation pipelines, custom model training, and production-ready toolkits.

If your organization needs enterprise-grade speed and robust pipeline engineering:

- 💼 **Custom AI Pipelines:** Contact Superklok Labs for bespoke automation tools.
- 🛠 **Premium Production Tools:** Explore our portfolio and hire on [Upwork](https://www.upwork.com/freelancers/~01a2b86360ffeb733e) or browse our [Contra](https://contra.com/Superklok) digital listings.