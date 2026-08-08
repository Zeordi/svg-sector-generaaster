"""
SVG Sector Generator Module

Generates SVG circular sector (pie slice) based on radius and angle.
Uses svgwrite library for proper SVG structure.
"""

import math
import svgwrite


def generate_sector_svg(radius: float, angle: float, unit: str = "deg") -> str:
    """
    Generate an SVG circular sector based on radius and angle.
    
    Args:
        radius: Radius of the circle (must be > 0)
        angle: Angle of the sector in degrees or radians (must be >= 0)
        unit: Unit of angle - "deg" for degrees or "rad" for radians (default: "deg")
    
    Returns:
        SVG string representation of the sector
    
    Raises:
        ValueError: If radius <= 0 or angle < 0
    """
    # Validation
    if radius <= 0:
        raise ValueError("Radius must be greater than 0")
    if angle < 0:
        raise ValueError("Angle must be >= 0")
    
    # Convert angle to radians
    angle_rad = angle if unit == "rad" else math.radians(angle)
    
    # Handle edge cases
    if angle_rad == 0:
        # Return minimal SVG for zero angle
        return _create_empty_svg(radius)
    
    # Normalize angle to [0, 2π]
    angle_rad = angle_rad % (2 * math.pi)
    if angle_rad == 0:
        angle_rad = 2 * math.pi  # Full circle
    
    # Calculate points on the circle
    center = (0, 0)
    start_point = (radius, 0)  # Start at rightmost point (0°)
    
    # Calculate end point using trigonometry
    end_x = radius * math.cos(angle_rad)
    end_y = radius * math.sin(angle_rad)
    end_point = (end_x, end_y)
    
    # Determine large-arc-flag: 1 if angle > 180° (π radians), else 0
    large_arc_flag = 1 if angle_rad > math.pi else 0
    
    # Build SVG path data
    # M = Move to center, L = Line to start, A = Arc to end, Z = Close path
    path_data = (
        f"M {center[0]},{center[1]} "  # Move to center
        f"L {start_point[0]},{start_point[1]} "  # Line to start point
        f"A {radius},{radius} 0 {large_arc_flag} 1 {end_point[0]},{end_point[1]} "  # Arc to end point
        f"Z"  # Close path (back to center)
    )
    
    # Calculate viewBox with padding
    padding = 10
    viewbox_size = 2 * radius + 2 * padding
    viewbox_min = -radius - padding
    
    # Create SVG using svgwrite
    dwg = svgwrite.Drawing(
        size=(viewbox_size, viewbox_size),
        viewBox=f"{viewbox_min} {viewbox_min} {viewbox_size} {viewbox_size}"
    )
    
    # Add the path to the drawing
    dwg.add(dwg.path(
        d=path_data,
        fill="steelblue",
        stroke="black",
        stroke_width=2
    ))
    
    # Return SVG as string
    return dwg.tostring()


def _create_empty_svg(radius: float) -> str:
    """
    Create a minimal SVG for zero angle case.
    
    Args:
        radius: Radius for viewBox calculation
    
    Returns:
        Minimal SVG string
    """
    padding = 10
    viewbox_size = 2 * radius + 2 * padding
    viewbox_min = -radius - padding
    
    dwg = svgwrite.Drawing(
        size=(viewbox_size, viewbox_size),
        viewBox=f"{viewbox_min} {viewbox_min} {viewbox_size} {viewbox_size}"
    )
    
    # Just a point at the center or a minimal line
    dwg.add(dwg.circle(
        center=(0, 0),
        r=1,
        fill="steelblue",
        stroke="black"
    ))
    
    return dwg.tostring()
