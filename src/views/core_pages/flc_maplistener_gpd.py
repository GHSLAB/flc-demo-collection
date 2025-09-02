# dash
from dash import html, dcc
from dash.dependencies import Input, Output, State

## fac
import feffery_antd_components as fac
from feffery_dash_utils.style_utils import style
import feffery_leaflet_components as flc

# appconfig
from server import app
from configs.layout_config import LayoutConfig
from configs.map_config import MapConfig, Basemap

# third_party
import json
import time
import pandas as pd
import geopandas as gpd

from models.ss_net import gdf_ss_net, filter_by_bbox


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
                            fac.AntdSpin(fac.AntdText(id="map-spin"), text="loading"),
                            flc.LeafletMap(
                                [
                                    flc.LeafletMapListener(id="map-listener"),
                                    flc.LeafletLayerGroup(id="ss-net"),
                                    flc.LeafletTileLayer(
                                        url=Basemap.arcgis_imagery,
                                        opacity=0.5,
                                    ),
                                ],
                                id="map",
                                center=MapConfig.init_center,
                                zoom=MapConfig.init_zoom,
                                style=style(height="100%", width="100%"),
                            ),
                        ],
                        span=18,
                    ),
                    fac.AntdCol(
                        [
                            html.Div(
                                [
                                    html.Pre(
                                        id="map-bounds-viewer",
                                        style=style(
                                            height="calc(100% - 20px)",
                                            maxheight="80vh",
                                            maxwidth="calc(100% - 20px)",
                                            overflowY="scroll",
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
    [
        # Output("map-spin", "children"),
        Output("map-bounds-viewer", "children"),
        Output("ss-net", "children"),
    ],
    Input("map-listener", "_bounds"),
    State("map-listener", "_zoom"),
    running=[(Output("map-spin", "children"), True, False)],
)
def map_listen_date_show(bounds, zoom):
    if bounds and zoom > 12:
        bbox = (
            float(bounds["minx"]),
            float(bounds["miny"]),
            float(bounds["maxx"]),
            float(bounds["maxy"]),
        )

        gdf_ss_net_filter = filter_by_bbox(gdf_ss_net, bbox)
        gdf_ss_net_filter_geojson = gdf_ss_net_filter.to_geo_dict()

        # time.sleep(1)

        return [
            f"zoom: {zoom}\n\n"
            + f"bbox: {json.dumps(bounds, indent=2)}"
            + "\n"
            + "\n"
            + f"count: {len(gdf_ss_net_filter)}"
            + "\n"
            + json.dumps(gdf_ss_net_filter_geojson, indent=4),
            flc.LeafletGeoJSON(
                data=gdf_ss_net_filter_geojson,
                featureIdField="tid",
                # mode="selectable",
                # selectMode="multiple",
                selectedStyle={
                    "weight": 3,
                    "color": "#666",
                    "dashArray": "",
                },
                fitBounds=False,
                hoverable=True,
                hoverStyle={"fillOpacity": 0.8, "color": "white"},
                showTooltip=True,
                featureTooltipField="oid",
            ),
        ]
    else:
        return [
            zoom,
            None,
        ]


# @app.callback([Output("ss-net", "children")], Input("map-listener", "_bounds"))
# def map_listen_filter_by_bbox(bounds):
#     if bounds:
#         bbox = (
#             float(bounds["minx"]),
#             float(bounds["miny"]),
#             float(bounds["maxx"]),
#             float(bounds["maxy"]),
#         )

#         gdf_ss_net_filter = filter_by_bbox(gdf_ss_net, bbox)
#         return [flc.LeafletGeoJSON(data=gdf_ss_net_filter.to_json())]
