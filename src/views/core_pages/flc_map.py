
from dash import html
import feffery_antd_components as fac
from feffery_dash_utils.style_utils import style

def render():
    #"子页面：首页渲染简单示例

    return fac.AntdSpace(
        [
            fac.AntdBreadcrumb(items=[{"title": "新页面"}, {"title": "flc基础地图"}]),
            fac.AntdAlert(
                type="info",
                showIcon=True,
                message="flc_map",
                description=fac.AntdText(
                    [
                        "flc基础地图示例",
                        html.Br(),
                        "本页面模块路径：",
                        fac.AntdText("./views/core_pages/flc_map.py", strong=True),
                    ]
                ),
            ),
        ],
        direction="vertical",
        style=style(width="100%"),
    )
