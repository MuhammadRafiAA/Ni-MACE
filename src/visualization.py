"""Interactive Plotly visualization for one Ni structure and force fields."""

from __future__ import annotations

import numpy as np
import plotly.graph_objects as go


def _cell_edges(cell: np.ndarray):
    corners = np.array(
        [[0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0],
         [0, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 1]], dtype=float
    ) @ cell
    edges = [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6),
             (6, 7), (7, 4), (0, 4), (1, 5), (2, 6), (3, 7)]
    return [(corners[i], corners[j]) for i, j in edges]


def _vector_trace(positions, vectors, color, name, scale):
    ends = positions + scale * vectors
    xs, ys, zs = [], [], []
    for start, end in zip(positions, ends):
        xs.extend([start[0], end[0], None])
        ys.extend([start[1], end[1], None])
        zs.extend([start[2], end[2], None])
    return go.Scatter3d(
        x=xs, y=ys, z=zs, mode="lines", name=name,
        line={"color": color, "width": 6}, hoverinfo="skip"
    )


def make_force_figure(result: dict, vector_scale: float = 0.18) -> go.Figure:
    atoms = result["atoms"]
    positions = atoms.get_positions()
    ref = result["reference_forces"]
    pred = result["predicted_forces"]
    fig = go.Figure()

    cell = np.asarray(atoms.cell.array, dtype=float)
    for start, end in _cell_edges(cell):
        fig.add_trace(go.Scatter3d(
            x=[start[0], end[0]], y=[start[1], end[1]], z=[start[2], end[2]],
            mode="lines", line={"color": "#8994A5", "width": 3, "dash": "dash"},
            showlegend=False, hoverinfo="skip"
        ))

    fig.add_trace(go.Scatter3d(
        x=positions[:, 0], y=positions[:, 1], z=positions[:, 2],
        mode="markers+text", text=[f"Ni{i}" for i in range(len(atoms))],
        textposition="top center", name="Ni atoms",
        marker={"size": 9, "color": "#27AE60"},
        hovertemplate="%{text}<br>x=%{x:.3f} Å<br>y=%{y:.3f} Å<br>z=%{z:.3f} Å<extra></extra>"
    ))
    fig.add_trace(_vector_trace(positions, ref, "#FF4545", "DFT force", vector_scale))
    fig.add_trace(_vector_trace(positions, pred, "#3288FF", "MACE force", vector_scale))
    fig.update_layout(
        title=f"{atoms.info.get('config_id', 'Ni structure')} — DFT vs MACE forces",
        template="plotly_dark", height=700,
        scene={"aspectmode": "data", "xaxis_title": "X (Å)",
               "yaxis_title": "Y (Å)", "zaxis_title": "Z (Å)"},
        legend={"orientation": "h", "y": 1.08},
    )
    return fig
