"""Offline unit tests for the refrigerator water dispenser."""

from datetime import timedelta
import unittest
from unittest.mock import MagicMock

from gehomesdk import (
    ErdCode,
    ErdCodeType,
    ErdFullNotFull,
    ErdHotWaterStatus,
    ErdPodStatus,
    ErdPresent,
    HotWaterStatus,
)

from custom_components.ge_home.entities.fridge import GeDispenser


def _attributes(time_until_ready: timedelta) -> dict[str, object]:
    values: dict[ErdCodeType, object] = {
        ErdCode.HOT_WATER_SET_TEMP: 90,
        ErdCode.HOT_WATER_STATUS: HotWaterStatus(
            status=ErdHotWaterStatus.HEATING,
            time_until_ready=time_until_ready,
            current_temp=42,
            tank_full=ErdFullNotFull.NA,
            brew_module=ErdPresent.NA,
            pod_status=ErdPodStatus.NA,
        ),
    }
    api = MagicMock()
    api.appliance.get_erd_value.side_effect = values.__getitem__
    return GeDispenser(api).extra_state_attributes


class TestTimeUntilReady(unittest.TestCase):
    """The time until hot water is ready is short, so it includes seconds."""

    def test_includes_seconds(self) -> None:
        attributes = _attributes(timedelta(seconds=117))
        self.assertEqual("0:01:57", attributes["time_until_ready"])

    def test_absent_when_not_heating(self) -> None:
        self.assertNotIn("time_until_ready", _attributes(timedelta()))
