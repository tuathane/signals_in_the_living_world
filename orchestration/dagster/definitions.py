from dagster import Definitions

from .assets.bronze_assets import bronze_assets
from .assets.silver_assets import silver_assets
from .assets.gold_assets import gold_assets

definitions = Definitions(assets=[*bronze_assets, *silver_assets, *gold_assets])
