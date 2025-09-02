import dash
from dash import html, dcc
import feffery_antd_components as fac
from feffery_dash_utils.style_utils import style

import feffery_leaflet_components as flc
from feffery_dash_utils.style_utils import style

from dash.dependencies import Input, Output, State

from configs.layout_config import LayoutConfig
from configs.map_config import MapConfig, Basemap

from server import app

import json


def render():
    # "子页面：首页渲染简单示例

    return fac.AntdSpace(
        [
            dcc.Store(id="map-drawing-cache", storage_type="local"),
            fac.AntdBreadcrumb(items=[{"title": "新页面"}, {"title": "地图绘制监听"}]),
            fac.AntdRow(
                [
                    fac.AntdCol(
                        [
                            flc.LeafletMap(
                                [
                                    flc.LeafletMapListener(id="map-drawing-listener"),
                                    flc.LeafletTileLayer(
                                        url=Basemap.arcgis_imagery,
                                        opacity=0.5,
                                    ),
                                ],
                                id="map-drawing",
                                center=MapConfig.init_center,
                                zoom=MapConfig.init_zoom,
                                editToolbar=True,
                                editToolbarControlsOptions=dict(
                                    drawMarker=True,
                                    drawCircleMarker=True,
                                    drawPolyline=False,
                                    drawRectangle=True,
                                    drawPolygon=True,
                                    drawCircle=True,
                                    cutPolygon=True,
                                ),
                                maxDrawnShapes=2,
                                style=style(height="100%", width="100%"),
                            )
                        ],
                        span=18,
                    ),
                    fac.AntdCol(
                        [
                            html.Div(
                                [
                                    html.Pre(
                                        "无数据",
                                        id="map-drawing-viewer",
                                        style=style(
                                            height="calc(100% - 20px)",
                                            maxheight="80vh",
                                            maxwidth="calc(100% - 20px)",
                                            overflowY="scroll",
                                            # overflowX="scroll",
                                        ),
                                    )
                                ],
                                style=style(
                                    padding="10px",
                                    height="calc(100% - 20px)",
                                    width="100%",
                                    borderRadius=10,
                                    border="1px solid #ccc",
                                    boxShadow="0 0 10px rgba(0, 0, 0, 0.1)",
                                    # backgroundColor="blue",
                                ),
                            )
                        ],
                        span=6,
                    ),
                ],
                gutter=(10, 10),
                style=style(
                    height="calc(100vh - 180px)",
                    width=f"calc(100vw - {LayoutConfig.core_side_width}px -100px)",
                ),
            ),
        ],
        direction="vertical",
        style=style(width="100%"),
    )


@app.callback(
    Output("map-drawing-viewer", "children"),
    Input("map-drawing", "_drawnShapes"),
    prevent_initial_call=True,
)
def map_drawing_date_show(data):
    if data:
        return json.dumps(data, indent=2)
