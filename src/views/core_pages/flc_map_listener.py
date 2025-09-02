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
            dcc.Store(id="map-listener-cache", storage_type="local"),
            fac.AntdBreadcrumb(items=[{"title": "新页面"}, {"title": "地图属性监听"}]),
            fac.AntdRow(
                [
                    fac.AntdCol(
                        [
                            flc.LeafletMap(
                                [
                                    flc.LeafletMapListener(id="map-listener"),
                                    flc.LeafletTileLayer(
                                        url=Basemap.arcgis_imagery,
                                        opacity=0.5,
                                    ),
                                ],
                                id="map",
                                center=MapConfig.init_center,
                                zoom=MapConfig.init_zoom,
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
                                        id="map-listener-viewer",
                                        style=style(
                                            maxheight="calc(100% - 20px)",
                                            maxwidth="calc(100% - 20px)",
                                            overflowY="auto",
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


### callback
## 地图属性缓存
@app.callback(
    [
        Output("map", "center"),
        Output("map", "zoom"),
    ],
    Input("map-listener-cache", "data"),
)
def map_listen_date_cache(data):
    if data:
        return [data["center"], data["zoom"]]
    else:
        return [MapConfig.init_center, MapConfig.init_zoom]


# 地图属性监听回调
@app.callback(
    Output("map-listener-cache", "data"),
    [
        Input("map-listener", "_zoom"),
        Input("map-listener", "_bounds"),
        Input("map-listener", "_center"),
        Input("map-listener", "_clickedLatLng"),
    ],
    prevent_initial_call=True,
)
def map_listen_date_store(zoom, bounds, center, clickedLatLng):
    if zoom:
        return {
            "zoom": zoom,
            "bounds": bounds,
            "center": center,
            "clickedLatLng": clickedLatLng,
        }


@app.callback(
    Output("map-listener-viewer", "children"),
    Input("map-listener-cache", "data"),
    [
        State("map-listener-cache", "id"),
        State("map-listener-cache", "storage_type"),
        State("map-listener-cache", "modified_timestamp"),
    ],
    prevent_initial_call=True,
)
def map_listen_date_show(data, id, storage_type, modified_timestamp):
    if data:
        cache_dict = {
            "id": id,
            "modified_timestamp": modified_timestamp,
            "storage_type": storage_type,
            "data": data,
        }

        return json.dumps(cache_dict, indent=2, ensure_ascii=False)
