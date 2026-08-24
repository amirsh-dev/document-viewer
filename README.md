# Local Reference Viewer

A lightweight local web application for managing and reviewing my programming reference documents.

## 📌 About

I created this project as a personal reference system for the programming topics I study.

My workflow is based on creating summaries from different programming references. I use AI to summarize the material according to a structure and format that I have defined, then save the summaries as `.docx` files.

As the number of reference documents increased, I wanted a simple way to:

* The main reason : Quickly translate unfamiliar English words while reading.
* Keep all of my references organized in one place.
* Review my summarized materials whenever I need them.
* Browse the documents directly inside a web browser.
* Maintain a structured list of the topics I have studied.

The browser-based viewer is particularly useful because browser translation extensions can be used directly on the rendered document. This allows me to select an unfamiliar word and see its translation without having to copy and paste it into another application.

---

## ✨ Features

### Current

* 📄 Display `.docx` documents directly in the browser.
* 📚 Automatically list available documents from the `documents` directory.
* 🔢 Natural sorting for document names.
* 🖱️ Select and switch between documents from the sidebar.
* 🌐 Browser-based text selection and translation support.
* 🖥️ Local HTTP server with Python.
* 🎨 Dark-themed interface.
* 📱 Basic responsive layout.
* 🔒 Protection against path traversal when accessing documents and assets.

### Planned

* 🔍 Search inside documents.
* 🏷️ Categorization and tagging of references.
* 📑 Better document navigation.
* ⭐ Favorite / frequently used references.
* 📝 Personal notes and annotations.
* 🌙 Theme customization.
* 🎨 Improved UI/UX.
* 🖼️ Support for additional assets such as images and custom fonts.
* 💾 Persistent user settings.
* 📊 Reading and study progress.
* ⌨️ Keyboard shortcuts.
* 📱 Improved mobile support.

---

## 🗂️ Project Structure

```text
project/
│
├── documents/
│   ├── JavaScript-Basics.docx
│   ├── Functions.docx
│   ├── Arrays.docx
│   └── ...
│
├── assets/
│   └── favicon.png
│
└── server.py
```

### `documents/`

Contains the summarized `.docx` reference files.

These documents are generated from my personal study workflow and organized according to the topics I want to review later.

### `assets/`

Contains static assets used by the application.

Currently it contains the favicon, but it is intended to contain additional assets such as:

* Images
* Fonts
* Icons
* Other static resources

### `server.py`

The main application file.

It provides:

* A local HTTP server.
* A REST-like endpoint for retrieving the document list.
* An endpoint for serving individual `.docx` files.
* Static asset serving.
* The HTML/CSS/JavaScript frontend.
* Basic path traversal protection.
* Natural sorting for document names.

---

## ⚙️ How It Works

The application runs a small local HTTP server using Python's built-in `http.server` module.

The server exposes the available documents through:

```text
GET /api/files
```

Individual documents can then be requested through:

```text
GET /api/file/<filename>
```

The browser receives the `.docx` file and uses **Mammoth.js** to convert the document into HTML for display.

```text
DOCX
  │
  ▼
Python Local Server
  │
  ▼
Browser
  │
  ▼
Mammoth.js
  │
  ▼
HTML Viewer
```

This approach allows the documents to remain as `.docx` files while still being readable directly inside the browser.

---

## 🛠️ Technologies

* **Python**
* **HTTP Server**
* **HTML**
* **CSS**
* **JavaScript**
* **Mammoth.js**
* **DOCX**

The project intentionally uses a lightweight architecture without a backend framework or database.

---

## 🚀 Getting Started

### Requirements

* Python 3.x
* A modern web browser

No external Python packages are currently required.

### 1. Clone the repository

```bash
git clone https://github.com/amirsh-dev/document-viewer
cd document-viewer
```

### 2. Add your documents

Place your `.docx` files inside:

```text
documents/
```

### 3. Start the server

```bash
python server.py
```

The server will start on:

```text
http://127.0.0.1:8000
```

Open the address in your browser and select a document from the sidebar.

---

## 🧠 Why I Built It

This project started as a personal solution to a problem in my own learning workflow.

Instead of keeping programming references scattered across different applications, I wanted to build a small system around the way I actually study:

```text
Reference
   ↓
AI-assisted Summary
   ↓
DOCX
   ↓
Local Reference Library
   ↓
Browser Viewer
   ↓
Review + Translation
```

The goal is not to replace Word or other document applications.

The goal is to make my own programming reference library easier to **organize, access, read, and review**.

---

## 📈 Roadmap

* [x] Local Python server
* [x] DOCX file listing
* [x] DOCX browser viewer
* [x] Natural file sorting
* [x] Static asset support
* [x] Basic responsive layout
* [x] Path traversal protection
* [ ] Document search
* [ ] Categories and tags
* [ ] Favorites
* [ ] Reading progress
* [ ] Notes and annotations
* [ ] Improved responsive design
* [ ] UI/UX improvements
* [ ] Custom fonts and additional assets
* [ ] Additional document management features

---

## 📄 License

This project is primarily built for personal use and learning.

If you find the project useful, feel free to use the idea or adapt the implementation for your own reference workflow.
