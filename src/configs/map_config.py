from typing import List, Dict


class MapConfig:
    init_center: dict = {"lng": 118.6, "lat": 24.90}
    init_zoom: int = 15

class Basemap:
    # https://flc.feffery.tech/LeafletTileLayer
    arcgis_imagery: str = "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}"
    arcgis_topo: str = "https://server.arcgisonline.com/ArcGIS/rest/services/World_Topo_Map/MapServer/tile/{z}/{y}/{x}"
    arcgis_street: str = "https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}"
    arcgis_terrain: str = "https://server.arcgisonline.com/ArcGIS/rest/services/World_Terrain_Base/MapServer/tile/{z}/{y}/{x}"
    arcgis_light_gray: str = "https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Light_Gray_Base/MapServer/tile/{z}/{y}/{x}"
    arcgis_ocean: str = "https://server.arcgisonline.com/ArcGIS/rest/services/Ocean/World_Ocean_Base/MapServer/tile/{z}/{y}/{x}"

    @classmethod
    def list(cls):
        """
        获取Basemap 所有url List
        """

        # 获取Basemap类中所有属性
        basemap_attrs = dir(Basemap)

        # # 过滤出字符串类型的对象
        basemap_str_objects = []
        for attr in basemap_attrs:
            if not attr.startswith("__") and not callable(getattr(Basemap, attr)):
                attr_value = getattr(Basemap, attr)
                if isinstance(attr_value, str):
                    basemap_str_objects.append(attr_value)

        return basemap_str_objects
