from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import json
import mimetypes
import urllib.parse
import re


def natural_sort_key(name):
    return [
        int(part) if part.isdigit() else part.lower()
        for part in re.split(r'(\d+)', name)
    ]

HOST = "127.0.0.1"
PORT = 8000

BASE_DIR = Path(__file__).parent.resolve()
DOCUMENTS_DIR = BASE_DIR / "documents"


class Handler(BaseHTTPRequestHandler):

    def send_json(self, data, status=200):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")

        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", len(body))
        self.end_headers()

        self.wfile.write(body)

    def do_GET(self):

        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        
        # لیست فایل‌های DOCX
        if path == "/api/files":
            files = sorted(
    [
        file.name
        for file in DOCUMENTS_DIR.iterdir()
        if file.is_file() and file.suffix.lower() == ".docx"
    ],
    key=natural_sort_key
)

            self.send_json(files)
            return

        # دریافت فایل DOCX
        if path.startswith("/api/file/"):
            filename = urllib.parse.unquote(
                path[len("/api/file/"):]
            )

            file_path = (DOCUMENTS_DIR / filename).resolve()

            # جلوگیری از Path Traversal
            if (
                DOCUMENTS_DIR not in file_path.parents
                or not file_path.is_file()
                or file_path.suffix.lower() != ".docx"
            ):
                self.send_json(
                    {"error": "File not found"},
                    404
                )
                return

            data = file_path.read_bytes()

            self.send_response(200)
            self.send_header(
                "Content-Type",
                "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
            )
            self.send_header(
                "Content-Length",
                len(data)
            )
            self.send_header(
                "Content-Disposition",
                "inline"
            )
            self.end_headers()

            self.wfile.write(data)
            return


        # فایل‌های assets
        if path.startswith("/assets/"):

            filename = urllib.parse.unquote(
                path[len("/assets/"):]
            )

            file_path = (BASE_DIR / "assets" / filename).resolve()

            assets_dir = (BASE_DIR / "assets").resolve()

            if (
                assets_dir not in file_path.parents
                or not file_path.is_file()
            ):
                self.send_error(404)
                return

            data = file_path.read_bytes()

            content_type, _ = mimetypes.guess_type(file_path.name)

            self.send_response(200)
            self.send_header(
                "Content-Type",
                content_type or "application/octet-stream"
            )
            self.send_header(
                "Content-Length",
                len(data)
            )
            self.end_headers()

            self.wfile.write(data)
            return










        # فایل HTML اصلی
        if path == "/" or path == "/index.html":
            html = self.get_html().encode("utf-8")

            self.send_response(200)
            self.send_header(
                "Content-Type",
                "text/html; charset=utf-8"
            )
            self.send_header(
                "Content-Length",
                len(html)
            )
            self.end_headers()

            self.wfile.write(html)
            return

        self.send_error(404)

    def get_html(self):

        return r"""<!DOCTYPE html>
<html lang="en" dir="ltr">

<head>
    <meta charset="UTF-8">

    <meta
        name="viewport"
        content="width=device-width, initial-scale=1.0"
    >

    <title>Local DOCX Viewer</title>
    <link rel="icon" href="/assets/favicon.png" type="image/png">
    
    <script src="https://unpkg.com/mammoth@1.8.0/mammoth.browser.min.js"></script>

    <style>

        * {
    box-sizing: border-box;
}

body {
    margin: 0;
    font-family:
        Arial,
        Tahoma,
        sans-serif;

    background: #111;
    color: #e5e5e5;

    direction: ltr;
}

/* Header */

header {
    height: 64px;

    display: flex;
    align-items: center;

    padding: 0 24px;

    background: #181818;
    border-bottom: 1px solid #2a2a2a;
}

header h1 {
    margin: 0;
    font-size: 20px;
    color: #f5f5f5;
}


/* Main layout */

.app {
    display: flex;
    height: calc(100vh - 64px);
}


/* Sidebar */

.sidebar {
    width: 280px;

    background: #181818;

    border-right: 1px solid #2a2a2a;

    overflow-y: auto;

    padding: 16px;
}

.sidebar h2 {
    margin-top: 0;

    font-size: 15px;

    color: #888;
}


/* File buttons */

.file {
    width: 100%;

    border: 0;

    background: transparent;

    text-align: left;

    padding: 12px;

    border-radius: 8px;

    cursor: pointer;

    font-size: 14px;

    color: #d5d5d5;

    margin-bottom: 4px;
}

.file:hover {
    background: #242424;
}

.file.active {
    background: #252525;
    color: #4da3ff;
}


/* Viewer */

.viewer-container {
    flex: 1;

    overflow: auto;

    padding: 20px;

    background: #111;
}


/* DOCX page */

.document {
    width: 220mm;

    min-height: 297mm;

    margin: 0 auto;

    padding: 25mm 20mm;

    background: #fff;

    color: #111;

    box-shadow:
        0 4px 30px rgba(0, 0, 0, .45);
}


/* Document images */

.document img {
    max-width: 100%;
}


/* Document tables */

.document table {
    border-collapse: collapse;
    width: 100%;
}

.document td,
.document th {
    border: 1px solid #999;
    padding: 6px;
}


/* Empty / loading */

.empty {
    height: 100%;

    display: flex;

    align-items: center;
    justify-content: center;

    color: #777;

    font-size: 18px;
}

.loading {
    text-align: center;
    color: #777;
}


/* Scrollbar */

::-webkit-scrollbar {
    width: 10px;
    height: 10px;
}

::-webkit-scrollbar-track {
    background: #111;
}

::-webkit-scrollbar-thumb {
    background: #333;
    border-radius: 5px;
}

::-webkit-scrollbar-thumb:hover {
    background: #444;
}


/* Mobile */

@media (max-width: 900px) {

    .sidebar {
        width: 220px;
    }

    .viewer-container {
        padding: 20px;
    }

    .document {
        width: 100%;
        min-height: auto;
    }
}

    </style>
</head>

<body>

<header>
    <h1>Reference.docx</h1>
</header>

<div class="app">

    <aside class="sidebar">

        <h2>Files:</h2>

        <div id="fileList">
            در حال دریافت فایل‌ها...
        </div>

    </aside>

    <main class="viewer-container">

        <div
            id="document"
            class="document"
        >
            <div class="empty">
               Please select a file from sidebar.
            </div>
        </div>

    </main>

</div>


<script>

const fileList = document.getElementById("fileList");
const documentContainer = document.getElementById("document");


async function loadFiles() {

    try {

        const response = await fetch("/api/files");

        if (!response.ok) {
            throw new Error("Cannot load files");
        }

        const files = await response.json();

        fileList.innerHTML = "";

        if (files.length === 0) {

            fileList.innerHTML =
                "<p>هیچ فایل DOCX پیدا نشد.</p>";

            return;
        }

        files.forEach(filename => {

            const button =
                document.createElement("button");

            button.className = "file";

            button.textContent = filename;

            button.onclick = () => {
                openDocument(filename, button);
            };

            fileList.appendChild(button);

        });

    } catch (error) {

        console.error(error);

        fileList.innerHTML =
            "<p>خطا در دریافت فایل‌ها</p>";
    }
}


async function openDocument(filename, button) {

    document
        .querySelectorAll(".file")
        .forEach(item => {
            item.classList.remove("active");
        });

    button.classList.add("active");

    documentContainer.innerHTML =
        '<div class="loading">LOADING</div>';

    try {

        const response = await fetch(
            "/api/file/" + encodeURIComponent(filename)
        );

        if (!response.ok) {
            throw new Error("File not found");
        }

        const arrayBuffer =
            await response.arrayBuffer();

        const result =
            await mammoth.convertToHtml({
                arrayBuffer: arrayBuffer
            });

        documentContainer.innerHTML =
            result.value;

        console.log(
            "DOCX warnings:",
            result.messages
        );

    } catch (error) {

        console.error(error);

        documentContainer.innerHTML = `
            <div class="empty">
                خطا در باز کردن فایل
            </div>
        `;
    }
}


loadFiles();

</script>

</body>
</html>
"""


if __name__ == "__main__":

    DOCUMENTS_DIR.mkdir(exist_ok=True)

    server = HTTPServer(
        (HOST, PORT),
        Handler
    )

    print()
    print("================================")
    print(" Local DOCX Viewer")
    print("================================")
    print()
    print(
        f"Documents folder: {DOCUMENTS_DIR}"
    )
    print()
    print(
        f"Open: http://{HOST}:{PORT}"
    )
    print()
    print("Press CTRL+C to stop.")
    print()

    try:
        server.serve_forever()

    except KeyboardInterrupt:
        print("\nServer stopped.")

    finally:
        server.server_close()