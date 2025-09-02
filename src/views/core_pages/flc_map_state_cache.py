import dash
from dash import html, dcc, set_props
import feffery_antd_components as fac
from feffery_dash_utils.style_utils import style
import feffery_leaflet_components as flc


from dash.dependencies import Input, Output, State


from configs.layout_config import LayoutConfig
from configs.map_config import MapConfig, Basemap

from server import app

import json


def render():
    # "子页面：首页渲染简单示例

    return fac.AntdSpace(
        [  # 缓存地图中心、缩放状态谁
            dcc.Store(id="map-state-cache", storage_type="local"),
            fac.AntdBreadcrumb(items=[{"title": "新页面"}, {"title": "地图状态缓存"}]),
            fac.AntdButton("重置地图状态", id="clear-state-cache"),
            fac.AntdRow(
                [
                    fac.AntdCol(
                        [
                            flc.LeafletMap(
                                [
                                    flc.LeafletMapAction(id="map-action"),
                                    flc.LeafletMapListener(
                                        id="map-state-listener", initUpdate=False
                                    ),
                                    flc.LeafletTileLayer(
                                        url=Basemap.arcgis_imagery,
                                        opacity=0.5,
                                    ),
                                ],
                                id="map",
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
                                        id="map-state-viewer",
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
                    height="calc(100vh - 220px)",
                    width=f"calc(100vw - {LayoutConfig.core_side_width}px -100px)",
                ),
            ),
        ],
        direction="vertical",
        style=style(width="100%"),
    )


@app.callback(
    [
        Output("map-action", "mapActionConfig"),
        Output("map-state-cache", "data"),
    ],
    [
        Input("map-state-listener", "_center"),
        Input("map-state-listener", "_zoom"),
        Input("map-state-cache", "data"),
    ],
)
def sync_map_state(center, zoom, map_state_cache):
    if dash.ctx.triggered_id == "map-state-listener":
        print("map-state-listener:", center, zoom)
        return dash.no_update, {"center": center, "zoom": zoom}

    elif map_state_cache:
        print(
            "map-state-cache set view:",
            map_state_cache["center"],
            map_state_cache["zoom"],
        )
        return [
            {
                "type": "set-view",
                "center": map_state_cache["center"],
                "zoom": map_state_cache["zoom"],
            },
            dash.no_update,
        ]

    return [
        {
            "type": "set-view",
            "center": MapConfig.init_center,
            "zoom": MapConfig.init_zoom,
        },
        dash.no_update,
    ]


@app.callback(
    Output("map-state-viewer", "children"),
    Input("map-state-cache", "data"),
    [
        State("map-state-cache", "id"),
        State("map-state-cache", "storage_type"),
        State("map-state-cache", "modified_timestamp"),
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
    else:
        return dash.no_update


@app.callback(
    Input("clear-state-cache", "nClicks"),
)
def clear_state_cache(nClicks):
    if nClicks:
        set_props(
            "map-state-cache",
            {"data": None},
        )