"""Tái hiện độc lập hai quy tắc ở bản ghi trong biên bản ngày 17/12, không gọi ứng dụng."""
import re
import sqlite3
from contextlib import closing

# M7 9ca5492a ShortVideoBriefRules:424, M5 2b769228 m7-inbound.controller:16.
# fullmatch tương ứng so toàn mã, chỉ dùng với mã SKU của chương trình.
M7 = re.compile(r"[A-Za-z0-9._:-]{1,128}")
M5 = re.compile(r"[A-Za-z0-9][A-Za-z0-9/_.-]{0,63}")


def ma_video(suat):
    codes = {s["sku"] for s in suat if s["amount"] > 0}
    return {"ma_co_suat": len(codes),
            "m7_tu_choi": sum(not M7.fullmatch(s) for s in codes),
            "m5_tu_choi": sum(not M5.fullmatch(s) for s in codes),
            "hai_ben_nhan": sum(bool(M7.fullmatch(s) and M5.fullmatch(s)) for s in codes)}


def phieu_giu():
    # ebafda330, OpsCoreStockSnapshotJdbcRepository:32–33,72–76.
    # Mỗi đơn chỉ có một dòng đang giữ. Đối chiếu với lọc RETAIL ở
    # OpsCoreHoldSlipJdbcRepository:42,57,64. Giá trị thời gian giả tính theo phút.
    with closing(sqlite3.connect(":memory:")) as db:
        return db.execute("""
            WITH mau(source_channel, status, expires_at) AS (VALUES
                ('RETAIL','CONFIRMED',NULL), ('DISTRIBUTOR','RESERVED',11),
                ('RETAIL','RESERVED',10), ('RETAIL','RELEASED',NULL)),
            giu AS (SELECT * FROM mau WHERE status IN ('CONFIRMED', 'RELEASING')
                     OR (status = 'RESERVED' AND (expires_at IS NULL OR expires_at > :now)))
            SELECT count(*),count(*) FILTER(WHERE source_channel = 'RETAIL'),
                   count(*) FILTER(WHERE source_channel = 'DISTRIBUTOR') FROM giu
        """, {"now": 10}).fetchone()


if __name__ == "__main__":
    print("M3 ebafda330 (webHeldSlips, RETAIL, DISTRIBUTOR)", phieu_giu())
