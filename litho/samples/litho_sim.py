""" litho sim

calculates litho effects
"""

import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np

from litho.config import PATH
from litho.mask import Mask

if __name__ == "__main__":
    """polygon 2 mask"""
    # mp = [ [[-1,6],[-1, 2],[1, 2],[1, 1],[6, 1],[6, 0],[0, 0],[0, 1],[-2, 1],[-2, 6],[-1, 6]], \
    #   [[6, -1],[6, -2],[1, -2],[1, -3],[4, -3],[4, -6],[3, -6],[3, -4],[0, -4],[0, -1],[6, -1]] ]
    # m = Mask()
    # m.x_range = [-300.0,300.0]
    # m.y_range = [-300.0,300.0]
    # m.x_gridsize = 1.5
    # m.y_gridsize = 1.5
    # m.CD = 45
    # m.polygons = mp
    # m.poly2mask()

    """from GDS"""
    m = Mask()
    m.x_range = [-300.0, 300.0]
    m.y_range = [-300.0, 300.0]
    m.x_gridsize = 10
    m.y_gridsize = 10
    m.openGDS(PATH.gdsdir / "AND2_X4.gds", 10)
    m.maskfft()

    # Create subplots for displaying masks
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

    m.smooth()
    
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
        title="Lithography Simulation",
        xaxis_title="X (nm)",
        yaxis_title="Y (nm)",
        xaxis2_title="X (nm)",
        yaxis2_title="Y (nm)"
    )

    fig.show()
