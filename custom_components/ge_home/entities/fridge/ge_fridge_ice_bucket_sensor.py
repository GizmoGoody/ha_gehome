"""Ice bucket sensors with an icon that shows whether the bucket is full."""

from gehomesdk import ErdFullNotFull

from ..common import GeErdPropertySensor, GeErdSensor


def _bucket_icon(status: ErdFullNotFull | None) -> str:
    return "mdi:bucket" if status == ErdFullNotFull.FULL else "mdi:bucket-outline"


class GeFridgeIceBucketStatusSensor(GeErdSensor):
    """Overall status of the ice buckets."""

    def _get_icon(self) -> str | None:
        status = self.api.try_get_erd_value(self.erd_code)
        return _bucket_icon(getattr(status, "total_status", None))


class GeFridgeIceBucketPropertySensor(GeErdPropertySensor):
    """Status of the ice bucket in one compartment."""

    def _get_icon(self) -> str | None:
        status = self.api.try_get_erd_value(self.erd_code)
        return _bucket_icon(getattr(status, self.erd_property, None))
