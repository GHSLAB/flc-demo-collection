import dash
from dash import html, dcc, set_props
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
            # dcc.Store(id="map-drawing-cache", storage_type="local"),
            fac.AntdBreadcrumb(items=[{"title": "新页面"}, {"title": "地图底图"}]),
            fac.AntdRow(
                [
                    fac.AntdCol(
                        [
                            flc.LeafletMap(
                                [
                                    flc.LeafletTileLayer(
                                        id="tile-layer",
                                        # url=Basemap.arcgis_imagery,
                                        opacity=0.5,
                                    ),
                                ],
                                id="map-basemap",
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
                            ),
                            # 在地图实例相同的相对容器内放入图层切换器
                            flc.LeafletTileSelect(
                                id="tile-select",
                                selectedUrl=Basemap.arcgis_imagery,
                                urls=[
                                    {"url": basemap_url}
                                    for basemap_url in Basemap.list()
                                ],
                                # basemap 预览属性
                                center={"lng": 121.4, "lat": 31.2},
                                zoom=7,
                                containerVisible=False,  # 默认不展开
                            ),
                        ],
                        span=18,
                    ),
                    fac.AntdCol(
                        [
                            html.Div(
                                [
                                    html.Pre(
                                        id="map-basemap-viewer",
                                        style=style(
                                            height="calc(100% - 20px)",
                                            maxheight="80vh",
                                            width="calc(100% - 20px)",
                                            overflowY="scroll",
                                            overflowX="hidden",
                                            whiteSpace="pre-wrap",
                                            wordWrap="break-word",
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
    Output("tile-layer", "url"),
    Output("map-basemap-viewer", "children"),
    Input("tile-select", "selectedUrl"),
)
def change_tile_layer(selectedUrl):
    viewer = "Basemap List: \n\n" + json.dumps(
        Basemap.list(), indent=2, ensure_ascii=False
    ) + f"\n\nSelect Url: \n\n{selectedUrl}"
    return [selectedUrl, viewer]
