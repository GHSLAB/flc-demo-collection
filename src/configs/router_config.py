import re
from typing import List, Union


class RouterConfig:
    """路由配置参数"""

    # 与应用首页对应的pathname地址
    index_pathname: str = "/index"

    # 核心页面侧边菜单结构
    core_side_menu: List[dict] = [
        {
            "component": "ItemGroup",
            "props": {
                "title": "主要页面",
                "key": "主要页面",
            },
            "children": [
                {
                    "component": "Item",
                    "props": {
                        "title": "首页",
                        "key": "/",
                        "icon": "antd-home",
                        "href": "/",
                    },
                },
                #         {
                #             "component": "Item",
                #             "props": {
                #                 "title": "主要页面1",
                #                 "key": "/core/page1",
                #                 "icon": "antd-app-store",
                #                 "href": "/core/page1",
                #             },
                #         },
                #         {
                #             "component": "SubMenu",
                #             "props": {
                #                 "key": "子菜单演示",
                #                 "title": "子菜单演示",
                #                 "icon": "antd-catalog",
                #             },
                #             "children": [
                #                 {
                #                     "component": "Item",
                #                     "props": {
                #                         "key": "/core/sub-menu-page1",
                #                         "title": "子菜单演示1",
                #                         "href": "/core/sub-menu-page1",
                #                     },
                #                 },
                #                 {
                #                     "component": "Item",
                #                     "props": {
                #                         "key": "/core/sub-menu-page2",
                #                         "title": "子菜单演示2",
                #                         "href": "/core/sub-menu-page2",
                #                     },
                #                 },
                #                 {
                #                     "component": "Item",
                #                     "props": {
                #                         "key": "/core/sub-menu-page3",
                #                         "title": "子菜单演示3",
                #                         "href": "/core/sub-menu-page3",
                #                     },
                #                 },
                #             ],
                #         },
                #         {
                #             "component": "Item",
                #             "props": {
                #                 "title": "独立页面渲染入口页",
                #                 "key": "/core/independent-page",
                #                 "icon": "antd-app-store",
                #                 "href": "/core/independent-page",
                #             },
                #         },
                #         {
                #             "component": "Item",
                #             "props": {
                #                 "title": "独立通配页面渲染入口页",
                #                 "key": "/core/independent-wildcard-page",
                #                 "icon": "antd-app-store",
                #                 "href": "/core/independent-wildcard-page",
                #             },
                #         },
                #         {
                #             "component": "Item",
                #             "props": {
                #                 "title": "url参数提取示例",
                #                 "key": "/core/url-params-page",
                #                 "icon": "antd-link",
                #                 "href": "/core/url-params-page",
                #             },
                #         },
                #     ],
                # },
                # {
                #     "component": "ItemGroup",
                #     "props": {
                #         "title": "其他页面",
                #         "key": "其他页面",
                #     },
                #     "children": [
                #         {
                #             "component": "Item",
                #             "props": {
                #                 "title": "其他页面1",
                #                 "key": "/core/other-page1",
                #                 "icon": "antd-app-store",
                #                 "href": "/core/other-page1",
                #             },
                #         }
            ],
        },
        {
            "component": "ItemGroup",
            "props": {
                "title": "FLC",
                "key": "FLC",
            },
            "children": [
                {
                    "component": "Item",
                    "props": {
                        "title": "flc基础地图",
                        "key": "/core/flc_map",
                        "icon": "antd-menu",
                        "href": "/core/flc_map",
                    },
                },
                {
                    "component": "Item",
                    "props": {
                        "title": "地图底图",
                        "key": "/core/flc_basemap",
                        "icon": "antd-menu",
                        "href": "/core/flc_basemap",
                    },
                },
                {
                    "component": "Item",
                    "props": {
                        "title": "地图属性监听",
                        "key": "/core/flc_map_listen",
                        "icon": "antd-menu",
                        "href": "/core/flc_map_listen",
                    },
                },
                {
                    "component": "Item",
                    "props": {
                        "title": "fact图表",
                        "key": "/core/flc_factcolumn",
                        "icon": "antd-menu",
                        "href": "/core/flc_factcolumn",
                    },
                },
                {
                    "component": "Item",
                    "props": {
                        "title": "flc绘图监听",
                        "key": "/core/flc_drawing_listener",
                        "icon": "antd-menu",
                        "href": "/core/flc_drawing_listener",
                    },
                },
                {
                    "component": "Item",
                    "props": {
                        "title": "地图范围筛选",
                        "key": "/core/flc_maplisten_gpd",
                        "icon": "antd-menu",
                        "href": "/core/flc_maplisten_gpd",
                    },
                },
            ],
        },
                {
            "component": "ItemGroup",
            "props": {
                "title": "Geometry",
                "key": "Geometry",
            },
            "children": [
            ],
        },
        {'component': 'Item', 'props': {'title': '地图状态缓存', 'key': '/core/flc_map_state_cache', 'icon': 'antd-menu', 'href': '/core/flc_map_state_cache'}},
        {'component': 'Item', 'props': {'title': 'fac图例', 'key': '/core/flc_fac_legend', 'icon': 'antd-menu', 'href': '/core/flc_fac_legend'}}
    ]

    # 通配页面模式字典
    wildcard_patterns: dict = {
        "独立通配页面演示": re.compile(r"^/core/independent-wildcard-page/demo/(.*?)$")
    }

    # 有效页面pathname地址 -> 页面标题映射字典
    valid_pathnames: dict = {
        "/": "首页",
        index_pathname: "首页",
        "/core/page1": "主要页面1",
        "/core/sub-menu-page1": "子菜单演示1",
        "/core/sub-menu-page2": "子菜单演示2",
        "/core/sub-menu-page3": "子菜单演示3",
        "/core/independent-page": "独立页面渲染入口页",
        "/core/independent-wildcard-page": "独立通配页面渲染入口页",
        "/core/url-params-page": "url参数提取示例",
        "/core/other-page1": "其他页面1",
        "/404-demo": "404状态页演示",
        "/500-demo": "500状态页演示",
        # 独立渲染页面
        "/core/independent-page/demo": "独立页面演示示例",
        # 独立通配渲染页面
        wildcard_patterns["独立通配页面演示"]: "独立通配页面演示示例",
        "/core/flc_map_listen": "地图属性监听",  # 地图属性监听
        "/core/flc_map": "flc基础地图",  # flc基础地图示例
        "/core/flc_factcolumn": "fact图表",  # 这是由ADD_PAGE自动生成的 flc_factcolumn 页面的描述
        "/core/flc_drawing_listener": "flc绘图监听",  # 这是由ADD_PAGE自动生成的 flc_drawing_listener 页面的描述
        "/core/flc_basemap": "地图底图",  # 地图底图
        "/core/flc_maplisten_gpd": "地图范围筛选",  # 自动根据地图监听范围筛选几何
        "/core/flc_map_state_cache": "地图状态缓存",  # 保存地图操作状态
        "/core/flc_fac_legend": "fac图例",  # 使用fac组件创建图例
    }

    # 独立渲染展示的核心页面
    independent_core_pathnames: List[Union[str, re.Pattern]] = [
        "/core/independent-page/demo",
        wildcard_patterns["独立通配页面演示"],
    ]

    # 部分页面pathname对应要展开的子菜单层级
    side_menu_open_keys: dict = {
        "/core/sub-menu-page1": ["子菜单演示"],
        "/core/sub-menu-page2": ["子菜单演示"],
        "/core/sub-menu-page3": ["子菜单演示"],
    }
