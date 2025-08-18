from typing import List


class MapConfig:
    init_center: dict = {"lng": 118.6, "lat": 24.90}
    init_zoom: int = 15



    ## 常用底图配置
    BaseMap: List[dict] = [
        {
            "name": "local",
            "url": "http://localhost/tiles/{z}/{x}/{y}.png",
        },
        {
            "name": "ArcGIs Imagery",
            "url": "http://localhost/tiles/{z}/{x}/{y}.png",
        },
        {
            "name": "GeoQ CommunityENG",
            "url": "http://map.geoq.cn/arcgis/rest/services/ChinaOnlineCommunityENG/MapServer/tile/{z}/{y}/{x}",
        },
        {
            "name": "GeoQ Community",
            "url": "http://map.geoq.cn/ArcGIS/rest/services/ChinaOnlineCommunity/MapServer/tile/{z}/{y}/{x}",
        },
        {
            "name": "GeoQ StreetGray",
            "url": "http://map.geoq.cn/ArcGIS/rest/services/ChinaOnlineStreetGray/MapServer/tile/{z}/{y}/{x}",
        },
        {
            "name": "GeoQ StreetPurplishBlue",
            "url": "http://map.geoq.cn/ArcGIS/rest/services/ChinaOnlineStreetPurplishBlue/MapServer/tile/{z}/{y}/{x}",
        },
        {
            "name": "GeoQ StreetWarm",
            "url": "http://map.geoq.cn/ArcGIS/rest/services/ChinaOnlineStreetWarm/MapServer/tile/{z}/{y}/{x}",
        },
    ]
