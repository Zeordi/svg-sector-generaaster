# SVG Sector Generator

A web application that generates SVG circular sectors (pie slices) based on radius and angle. Built with FastAPI backend and simple web interface.

## Installation

1. Create virtual environment:
```bash
python -m venv venv
```

2. Activate virtual environment:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Run Commands

Start the server:
```bash
uvicorn main:app --reload
```

Open browser: `http://localhost:8000`

## Example API Calls

### Health Check
```bash
curl http://localhost:8000/health
```

### Generate SVG
```bash
curl -X POST http://localhost:8000/svg \
  -H "Content-Type: application/json" \
  -d '{"radius": 100, "angle": 90, "unit": "deg"}'
```

### Download SVG
```bash
curl http://localhost:8000/download?radius=100&angle=90&unit=deg -o sector.svg
```

## How SVG Geometry is Computed

1. **Coordinate System**: Center at (0, 0)
2. **Start Point**: Rightmost point at (radius, 0) - 0°
3. **End Point**: Calculated using trigonometry:
   - `end_x = radius × cos(angle)`
   - `end_y = radius × sin(angle)`
4. **Path Construction**:
   - `M` - Move to center
   - `L` - Line to start point
   - `A` - Arc to end point with large-arc-flag (1 if angle > 180°, else 0)
   - `Z` - Close path back to center
5. **ViewBox**: Calculated as `-radius-10` to `+radius+10` with padding
