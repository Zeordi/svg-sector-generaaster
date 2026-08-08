"""
FastAPI Application for SVG Sector Generator

Provides REST API endpoints for generating SVG circular sectors.
"""

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import Response, FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field, field_validator
from typing import Literal
from svg_generator import generate_sector_svg

app = FastAPI(title="SVG Sector Generator", version="1.0.0")

# Mount static files directory
app.mount("/static", StaticFiles(directory="static"), name="static")


# Pydantic models for request validation
class SectorRequest(BaseModel):
    """Request model for POST /svg endpoint."""
    radius: float = Field(..., gt=0, description="Radius of the circle (must be > 0)")
    angle: float = Field(..., ge=0, description="Angle of the sector (must be >= 0)")
    unit: Literal["deg", "rad"] = Field(default="deg", description="Unit of angle: 'deg' or 'rad'")

    @field_validator("radius")
    @classmethod
    def validate_radius(cls, v):
        if v <= 0:
            raise ValueError("Radius must be greater than 0")
        return v

    @field_validator("angle")
    @classmethod
    def validate_angle(cls, v):
        if v < 0:
            raise ValueError("Angle must be >= 0")
        return v


@app.get("/")
async def root():
    """Serve the main HTML page."""
    return FileResponse("static/index.html")


@app.get("/health")
async def health():
    """Health check endpoint."""
    return {"status": "ok"}


@app.post("/svg")
async def generate_svg(request: SectorRequest):
    """
    Generate SVG sector based on radius and angle.
    
    Returns SVG content with proper Content-Type header.
    """
    try:
        svg_content = generate_sector_svg(
            radius=request.radius,
            angle=request.angle,
            unit=request.unit
        )
        return Response(
            content=svg_content,
            media_type="image/svg+xml"
        )
      
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@app.get("/download")
async def download_svg(
    radius: float = Query(..., gt=0, description="Radius of the circle (must be > 0)"),
    angle: float = Query(..., ge=0, description="Angle of the sector (must be >= 0)"),
    unit: Literal["deg", "rad"] = Query(default="deg", description="Unit of angle: 'deg' or 'rad'")
):
    """
    Download SVG file with proper headers.
    
    Returns downloadable .svg file.
    """
    try:
        # Validate inputs
        if radius <= 0:
            raise HTTPException(status_code=400, detail="Radius must be greater than 0")
        if angle < 0:
            raise HTTPException(status_code=400, detail="Angle must be >= 0")
        
        svg_content = generate_sector_svg(
            radius=radius,
            angle=angle,
            unit=unit
        )
        
        # Create a temporary file-like response
        return Response(
            content=svg_content,
            media_type="image/svg+xml",
            headers={
                "Content-Disposition": f'attachment; filename="sector_r{radius}_a{angle}{unit}.svg"'
            }
        )
    except HTTPException:
        raise
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
