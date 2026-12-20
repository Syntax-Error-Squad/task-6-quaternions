import math
import pytest
from task_6_quaternions import Quaternion


def test_arithmetic():
    q1 = Quaternion(1, 2, 3, 4)
    q2 = Quaternion(1, -2, -3, 4)

    assert (q1 + q2).q == (2, 0, 0, 8)
    assert (q1 * q2).q == (-2, 24, -16, 8)
    assert q1.conjugate().q == (1, -2, -3, -4)
    assert q2.norm() == pytest.approx(math.sqrt(30))


def test_inverse():
    q = Quaternion(1, 1, 1, 1)
    assert (q * q.inverse()).q == pytest.approx((1, 0, 0, 0))

    with pytest.raises(ValueError):
        Quaternion(0, 0, 0, 0).inverse()


def test_single_rotations():
    qx = Quaternion.from_axis_angle((1, 0, 0), 90)
    qy = Quaternion.from_axis_angle((0, 1, 0), 180)
    qz = Quaternion.from_axis_angle((0, 0, 1), 90)

    assert qz.rotate((1, 0, 0)) == pytest.approx((0, 1, 0))
    assert qy.rotate((1, 0, 0)) == pytest.approx((-1, 0, 0))
    assert qx.rotate((0, 1, 0)) == pytest.approx((0, 0, 1))


def test_rotation_composition():
    qz = Quaternion.from_axis_angle((0, 0, 1), 90)
    qx = Quaternion.from_axis_angle((1, 0, 0), 90)
    v = (1, 0, 0)

    sequential = qx.rotate(qz.rotate(v))
    composed = (qx * qz).rotate(v)

    assert composed == pytest.approx((0, 0, 1))
    assert composed == pytest.approx(sequential)

def test_inverse_cache():
    q = Quaternion(1, 1, 1, 1)
    assert q.inverse() is q.inverse()
