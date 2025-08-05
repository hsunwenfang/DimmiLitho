#!/usr/bin/env python3
"""
Test script to verify Plotly integration with the DimmiLitho mask module
"""

import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots

from litho.mask import Mask

def test_plotly_mask():
    """Test basic mask functionality with Plotly visualization"""
    print("Creating mask object...")
    m = Mask(xmax=100, ymax=100, x_gridsize=2, y_gridsize=2)
    
    # Create simple polygon data for testing
    print("Creating test polygon...")
    mp = [[[-20, 20], [-20, -20], [20, -20], [20, 20], [-20, 20]]]
    m.polygons = mp
    m.poly2mask()
    
    print(f"Mask data shape: {m.data.shape}")
    print(f"Mask data range: {m.data.min()} to {m.data.max()}")
    
    # Test smoothing
    print("Applying smoothing...")
    m.smooth()
    print(f"Smoothed data shape: {m.sdata.shape}")
    
    # Create Plotly visualization
    print("Creating Plotly visualization...")
    fig = make_subplots(
        rows=1, cols=2,
        subplot_titles=('Original Mask', 'Smoothed Mask'),
        specs=[[{'type': 'xy'}, {'type': 'xy'}]]
    )

    # Add original mask
    fig.add_trace(
        go.Heatmap(
            z=m.data,
            x=np.linspace(m.x_range[0], m.x_range[1], m.data.shape[1]),
            y=np.linspace(m.y_range[0], m.y_range[1], m.data.shape[0]),
            colorscale='hot',
            name='Original',
            showscale=True
        ),
        row=1, col=1
    )

    # Add smoothed mask
    fig.add_trace(
        go.Heatmap(
            z=m.sdata,
            x=np.linspace(m.x_range[0], m.x_range[1], m.sdata.shape[1]),
            y=np.linspace(m.y_range[0], m.y_range[1], m.sdata.shape[0]),
            colorscale='hot',
            name='Smoothed',
            showscale=True
        ),
        row=1, col=2
    )

    # Update layout
    fig.update_layout(
        title="Test Mask Visualization with Plotly",
        xaxis_title="X (nm)",
        yaxis_title="Y (nm)",
        xaxis2_title="X (nm)",
        yaxis2_title="Y (nm)"
    )

    print("Plotly visualization created successfully!")
    print("Note: fig.show() would open the plot in a browser")
    
    # Instead of showing, just verify the figure was created
    print(f"Figure contains {len(fig.data)} traces")
    print("Test completed successfully!")

if __name__ == "__main__":
    test_plotly_mask()
