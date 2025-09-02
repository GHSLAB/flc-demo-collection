
from dash import html
import feffery_antd_components as fac
from feffery_dash_utils.style_utils import style


def render():
    #"子页面：首页渲染简单示例

    return fac.AntdSpace(
        [
            fac.AntdBreadcrumb(items=[{"title": "新页面"}, {"title": "fact图表"}]),
            fac.AntdAlert(
                type="info",
                showIcon=True,
                message="flc_factcolumn",
                description=fac.AntdText(
                    [
                        "这是由ADD_PAGE自动生成的 flc_factcolumn 页面的描述",
                        html.Br(),
                        "本页面模块路径：",
                        fac.AntdText("./views/core_pages/flc_factcolumn.py", strong=True),
                    ]
                ),
            ),
        ],
        direction="vertical",
        style=style(width="100%"),
    )