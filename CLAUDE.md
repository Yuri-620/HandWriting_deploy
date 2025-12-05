# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

HandwritingGenerator is a Chinese handwriting text image generator with two interfaces:
1. **Desktop Application**: PyQt6-based GUI for real-time preview and export
2. **Web Application**: Flask REST API backend + Vue 3 + Element Plus frontend (fully functional)

The application allows users to overlay custom handwritten text on background images with extensive styling controls (font, color, spacing, positioning, etc.). Both versions share the same fonts and backgrounds through symbolic links.

## Development Setup

### Desktop Application (PyQt6)
```bash
# Initialize environment (creates venv, installs PyQt6)
./init.sh

# Or manually:
python3 -m venv venv
source venv/bin/activate
pip install PyQt6

# Run the desktop application
python main.py
```

### Web Application (Flask + Vue)
```bash
# Quick start with provided script (recommended)
cd handwriting-web
./start.sh  # Starts both backend (port 5001) and frontend (port 3000)

# Or manually:
# Backend (Terminal 1)
cd handwriting-web/backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt  # Flask, Flask-CORS, Pillow, python-docx, gunicorn
python app.py  # Runs on http://localhost:5001 (development mode)

# Frontend (Terminal 2)
cd handwriting-web/frontend
npm install
npm run dev    # Development server on http://localhost:3000 (configured in vite.config.js)
npm run build  # Production build to dist/

# Important: Fonts and backgrounds are shared via symbolic links
# backend/static/fonts -> ../../../fonts
# backend/static/bgs -> ../../../bgs
# These links must exist for the web app to access fonts and backgrounds
# Create them if missing:
# cd handwriting-web/backend/static
# ln -s ../../../fonts fonts
# ln -s ../../../bgs bgs
```

## Architecture

### Desktop Application (main.py)

**Main Classes:**
- `HandFontWindow(QMainWindow)`: Main application window, coordinates UI and configuration
  - Manages all parameter sliders (position, size, spacing, font)
  - Calls `GraphicsView.addTextItem()` to render preview on parameter changes
  - Handles file selection dialogs for backgrounds and fonts

- `GraphicsView(QGraphicsView)`: Custom canvas for rendering and interaction
  - Renders background image + text overlay using QGraphicsScene
  - Mouse interactions:
    - Right-click drag: Draw coordinate annotation rectangles
    - Double-click: Remove annotation rectangles
    - Ctrl + scroll: Zoom in/out
    - Drag mode enabled for panning
  - Font caching mechanism (`loaded_fonts` dict) to avoid re-loading TTF files
  - `exportSceneToImage()`: Exports visible content to PNG (Ctrl+S shortcut)

- `ImageCreator(QDialog)`: Dialog for creating solid color backgrounds
  - User specifies dimensions, color, and opacity
  - Saves generated background to `./bgs/` directory

**Text Rendering Pipeline:**
1. User adjusts parameters in config panel → triggers `updateView()`
2. `updateView()` collects all parameters and calls `view.addTextItem()`
3. `addTextItem()` clears scene, loads background pixmap, creates QGraphicsTextItem
4. Loads custom TTF font from `./fonts/` (cached after first load)
5. Applies HTML-styled text with font weight, color, letter-spacing, line-height
6. Text is bounded by user-defined rect (x, y, width, height)

**Key Configuration Parameters:**
- Position: x, y coordinates (sliders support up to 2000x3000 for 4K images)
- Text area: width, height of text bounding box
- Font: TTF file selection from `./fonts/` directory
- Styling: size, weight (100-1000), color, letter-spacing, line-spacing
- Background: Image from `./bgs/` or create custom solid color

### Web Application (handwriting-web/)

**Backend Structure (`backend/`):**
- `app.py`: Flask application with REST API endpoints
  - `/api/render`: Generate handwriting image from parameters (POST)
  - `/api/download/<id>.png`: Download generated image
  - `/api/upload/word`: Extract text from .docx files
  - `/api/fonts`: List available fonts
  - `/api/backgrounds`: List available backgrounds
  - `/api/create-background`: Generate solid color background

- `services/image_generator.py`: Core image generation logic (mirrors desktop rendering)
- `services/word_parser.py`: Extract text from Word documents using python-docx
- `utils/text_wrapper.py`: Text wrapping utilities

**Frontend Structure (`frontend/`):**
- **Core**: Vue 3 + Vite + Element Plus UI framework
- **Components**:
  - `MainView.vue`: Main layout with left config panel + right preview canvas
  - `ConfigPanel.vue`: All parameter controls (text, font, colors, positioning, styling)
  - `PreviewCanvas.vue`: Image preview with zoom controls
  - `BackgroundCreator.vue`: Dialog for creating solid color backgrounds
  - `WordUploader.vue`: Upload .docx files and extract text
- **API Layer**: `api/handwriting.js` wraps all backend API calls with Axios
- **Auto-render**: Parameters changes trigger auto-render with 1s debounce
- **Features**: Real-time preview, zoom controls, keyboard shortcuts (Ctrl+S for export)

**Static Assets:**
- `static/fonts/`: Symbolic link to `../../fonts/` (shared with desktop app)
- `static/bgs/`: Symbolic link to `../../bgs/` (shared with desktop app)
- `uploads/`: Temporary storage for generated images (created automatically by app.py)

**Dependencies:**
- Backend: Flask 3.0.0, Flask-CORS 4.0.0, Pillow 10.2.0, python-docx 1.1.0, gunicorn 21.2.0
- Frontend: Vue 3.4+, Element Plus 2.5+, Axios 1.6+, Vite 5.0+

## Project Directories

```
/bgs/          - Background images (PNG/JPG)
/fonts/        - Handwriting TTF font files
/handwriting-web/
  /backend/    - Flask REST API
    /api/      - API route handlers
    /services/ - Business logic (image generation, word parsing)
    /utils/    - Helper utilities
    /static/   - Symlinks to shared fonts/bgs
    /uploads/  - Generated image storage
  /frontend/   - Vue.js web interface
/venv/         - Python virtual environment (created by init.sh)
```

## Important Implementation Details

### Font Loading
- Desktop: Uses `QFontDatabase.addApplicationFont()` with absolute paths
- Fonts are cached in `GraphicsView.loaded_fonts` dict to prevent re-loading
- Falls back to "Arial" if font loading fails
- Available fonts are hardcoded in combo box (main.py:193-201)

### Text Rendering
- Text uses HTML formatting for styling: `<div style='font-weight: X; color: Y; ...'>text</div>`
- Spaces replaced with `&nbsp;`, newlines with `<br>` for HTML rendering
- Letter spacing uses CSS `letter-spacing` in `em` units
- Line spacing uses CSS `line-height` as percentage

### Image Export
- Desktop: Uses QImage with Format_ARGB32_Premultiplied for transparency support
- Scene is rendered to image using `scene.render()` with content bounding rect
- Export triggered by Ctrl+S or export button

### Coordinate System
- Scene rect is fixed at 5000x5000 for large image support
- Slider ranges support 4K images (up to 2000x3000)
- Mouse coordinates displayed in status bar
- Right-click annotations show pixel coordinates on canvas

## Testing & Running

**Desktop Application:**
```bash
# After running ./init.sh or activating venv
python main.py
```

**Web Backend:**
```bash
cd handwriting-web/backend
source venv/bin/activate  # Activate virtual environment first
python app.py
# API available at http://localhost:5001
```

**Web Frontend:**
```bash
cd handwriting-web/frontend
npm run dev
# Dev server on http://localhost:3000 (configured in vite.config.js)
# Access at http://localhost:3000
```

## Code Patterns

### Adding New Fonts
1. Place TTF file in `/fonts/` directory
2. Add entry to combo box in `HandFontWindow.initConfigForm()` (main.py:193)
3. Web backend auto-discovers fonts in `static/fonts/`

### Adding New Backgrounds
1. Place image (PNG/JPG) in `/bgs/` directory
2. Files are auto-discovered by both desktop and web applications
3. Or use "创建一个纯色背景" button/API to generate programmatically

### Parameter Validation (Web API)
- Flask routes validate required fields and return 400 for missing params
- Font/background existence checked, returns 404 if not found
- Error handling with try/except blocks and traceback logging

## Important Notes

### Symbolic Links
The web application relies on symbolic links to share fonts and backgrounds with the desktop app:
- `handwriting-web/backend/static/fonts` → `../../../fonts/`
- `handwriting-web/backend/static/bgs` → `../../../bgs/`

If these links are missing, create them:
```bash
cd handwriting-web/backend/static
ln -s ../../../fonts fonts
ln -s ../../../bgs bgs
```

### Port Configuration
- **Desktop app**: No network ports (runs locally)
- **Web backend**: Port 5001 (configurable in app.py line 356)
- **Web frontend dev server**: Port 3000 (configured in vite.config.js line 13)
  - Vite proxy configured to forward `/api/*` requests to backend at `http://localhost:5001`
- **Production deployment**: Uses Gunicorn (port configured via deploy/gunicorn_config.py)

### File Paths
All file paths in main.py use relative paths from project root:
- Fonts: `./fonts/*.ttf`
- Backgrounds: `./bgs/*.{png,jpg}`
- Exports: Current working directory (user-specified filename)

Web backend uses relative paths from backend directory:
- Fonts: `./static/fonts/*.ttf` (via symlink)
- Backgrounds: `./static/bgs/*.{png,jpg}` (via symlink)
- Generated images: `./uploads/{uuid}.png`

### Frontend-Backend Communication
Frontend makes API calls to backend via Axios (configured in `frontend/src/api/handwriting.js`):
- In development: Vite proxy forwards `/api/*` requests to backend at `http://localhost:5001`
- All API endpoints are prefixed with `/api/`
- Image rendering uses POST `/api/render` and returns image ID
- Download uses GET `/api/download/{id}.png`

### Text Rendering Differences
- **Desktop (PyQt6)**: Uses HTML formatting with QGraphicsTextItem for rich text rendering
  - Supports CSS-like styling (font-weight, letter-spacing, line-height)
  - Text layout handled by Qt's HTML renderer
- **Web (Pillow)**: Uses pixel-perfect drawing with ImageDraw
  - Manually calculates character positions for letter-spacing
  - Simulates bold/weight with stroke effects (multi-pass rendering for font_weight > 600)
  - Line wrapping handled by `TextWrapper.wrap_text()` utility
