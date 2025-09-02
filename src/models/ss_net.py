import json
import pandas as pd
import geopandas as gpd


df_ss_net = pd.read_parquet(
    r"D:\ss_model_analyzer\data\parquet\qz202305自生成网格旅游人口模型\自生成网格表.parquet"
)

gdf_ss_net = gpd.GeoDataFrame(
    df_ss_net,
    geometry=gpd.GeoSeries.from_wkt(df_ss_net["wkt"]),
    crs="EPSG:4326",  # 设置合适的坐标系
)

gdf_ss_net['oid'] = gdf_ss_net['tid'].astype(str)


def filter_by_bbox(df, bbox):
    """
    根据xy坐标过滤DataFrame。

    参数:
    df (DataFrame): 输入的DataFrame。
    bbox (tuple): 边界框，格式为 (minx, miny, maxx, maxy)。

    返回:
    DataFrame: 过滤后的DataFrame。
    """
    minx, miny, maxx, maxy = bbox
    return df.loc[
        (df["x"] >= minx) 
        & (df["x"] <= maxx) 
        & (df["y"] >= miny) 
        & (df["y"] <= maxy)
    ]