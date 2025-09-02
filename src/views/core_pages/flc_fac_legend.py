from dash import html
import feffery_antd_components as fac
from feffery_dash_utils.style_utils import style
from dash.dependencies import Input, Output, State, MATCH, ALL

import dash
from server import app

import random
import json


def generate_random_colors(num_colors):
    return ["#{:06x}".format(random.randint(0, 0xFFFFFF)) for _ in range(num_colors)]


category_data = [
    {"ID": 1, "DLMC": "城乡建设用地", "DLBM": "H01", "RGB": "rgb(225,225,225)"},
    {"ID": 2, "DLMC": "非城乡建设用地", "DLBM": "H02", "RGB": "rgb(0,77,168)"},
    {"ID": 3, "DLMC": "水域", "DLBM": "E01", "RGB": "rgb(151,219,242)"},
    {"ID": 4, "DLMC": "生态保护用地", "DLBM": "E02", "RGB": "rgb(56,168,0)"},
    {"ID": 5, "DLMC": "非建设用地", "DLBM": "E03", "RGB": "rgb(127,127,63)"},
]


def render():
    # "子页面：首页渲染简单示例

    return fac.AntdSpace(
        [
            fac.AntdBreadcrumb(items=[{"title": "新页面"}, {"title": "fac图例"}]),
            fac.AntdRow(
                [
                    fac.AntdCol(
                        fac.AntdSpace(
                            [fac.AntdText("Checkable 图例")]
                            + [
                                html.Div(
                                    fac.AntdSpace(
                                        [
                                            fac.AntdConfigProvider(
                                                fac.AntdCenter(
                                                    fac.AntdCheckableTag(
                                                        id={
                                                            "type": "legend",
                                                            "index": i["DLBM"],
                                                        },
                                                        content=f"{i['DLBM']}",
                                                        checked=True,
                                                        style=style(
                                                            width=50,
                                                            color="black",
                                                            fontStyle="bold",
                                                        ),
                                                    ),
                                                ),
                                                primaryColor=i["RGB"].replace(",", " "),
                                            ),
                                            fac.AntdText(f"{i['DLBM']} {i['DLMC']}"),
                                        ],
                                        direction="horizontal",
                                    )
                                )
                                for i in category_data
                            ]
                            + [
                                html.Pre(
                                    id="legend-listener",
                                    style=style(
                                        height=400,
                                        width=350,
                                        backgroundColor="#E8E8E8",
                                        overflowY="auto",
                                    ),
                                )
                            ],
                            direction="vertical",
                        ),
                        span=6,
                        style=style(
                            backgroundColor="white",
                            borderRadius=10,
                            padding=15,
                            boxShadow="0 0 10px rgba(0, 0, 0, 0.5)",
                        ),
                    )
                ],
                gutter=[10, 10],
            ),
        ],
        direction="vertical",
        style=style(width="100%"),
    )

## 监听图例选择状态
@app.callback(
    Output("legend-listener", "children"),
    Input({"type": "legend", "index": ALL}, "checked"),
    State({"type": "legend", "index": ALL}, "id"),
    # prevent_initial_call=True,
)
def legend_listener(checked_list, id_list):
    # {id": {"type": "legend","index": "H01"},"checked": false},
    result = {
        "legend_status": [
            {"id": id_item, "checked": checked}
            for id_item, checked in zip(id_list, checked_list)
        ]
    }
    return json.dumps(result, indent=4, ensure_ascii=False)
