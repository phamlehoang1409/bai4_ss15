from bang_tai_xe_mo_rong import DriverIndex


def test_6_drivers():
    index = DriverIndex()
    for number in range(1, 7):
        index.put("TX%04d" % (1000 + number), "Tài xế %d" % number)
    assert index._capacity == 8
    assert index.size() == 6
    assert index.load_factor() == 0.75
    for number in range(1, 7):
        assert index.get("TX%04d" % (1000 + number)) == "Tài xế %d" % number


def test_7_drivers():
    index = DriverIndex()
    for number in range(1, 8):
        index.put("TX%04d" % (1000 + number), "Tài xế %d" % number)
    assert index._capacity == 16
    assert index.size() == 7
    assert index.load_factor() == 0.4375
    for number in range(1, 8):
        assert index.get("TX%04d" % (1000 + number)) == "Tài xế %d" % number


def test_update_same_driver_20_times():
    index = DriverIndex()
    for number in range(1, 21):
        index.put("TX1001", "Tên mới %d" % number)
    assert index._capacity == 8
    assert index.size() == 1
    assert index.get("TX1001") == "Tên mới 20"


def test_100_drivers_all_in_right_bucket():
    index = DriverIndex()
    for number in range(1, 101):
        index.put("TX%04d" % (1000 + number), "Tài xế %d" % number)
    assert index._capacity == 256
    assert index.size() == 100
    total = 0
    for bucket_idx, bucket in enumerate(index._buckets):
        for code, name in bucket:
            total += 1
            assert index._index(code) == bucket_idx
    assert total == 100
    for number in range(1, 101):
        assert index.get("TX%04d" % (1000 + number)) == "Tài xế %d" % number


def test_get_missing_code():
    index = DriverIndex()
    index.put("TX1001", "Tài xế 1")
    assert index.get("TX9999") is None
    assert index.get("TX9999", "Không có") == "Không có"
