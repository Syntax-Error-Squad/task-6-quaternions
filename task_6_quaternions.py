import math 

class Quaternion:
    def __init__(self, a, b, c, d):
        self.q = (a, b, c, d)
        self._inverse = None

    def __add__(self, other):
        a1, b1, c1, d1 = self.q
        a2, b2, c2, d2 = other.q
        return Quaternion(a1 + a2, b1 + b2, c1 + c2, d1 + d2)

    def __mul__(self, other):
        a1, b1, c1, d1 = self.q
        a2, b2, c2, d2 = other.q

        return Quaternion(
            a1*a2 - b1*b2 - c1*c2 - d1*d2,
            a1*b2 + b1*a2 + c1*d2 - d1*c2,
            a1*c2 - b1*d2 + c1*a2 + d1*b2,
            a1*d2 + b1*c2 - c1*b2 + d1*a2

        )


    def conjugate(self):
        a, b, c, d = self.q
        return Quaternion(a, -b, -c, -d)

    def norm(self):
        a, b, c, d = self.q
        return math.sqrt(a*a + b*b + c*c + d*d)
    
    def inverse(self):
        if self._inverse is None:
            a, b, c, d = self.q
            n2 = a*a + b*b + c*c + d*d
            if n2 == 0:
                raise ValueError("Нулевой кватернион не имеет обратного")
            self._inverse = Quaternion(a/n2, -b/n2, -c/n2, -d/n2)
        return self._inverse

    @staticmethod
    def from_axis_angle(axis, angle):
        x, y, z = axis

        length = math.sqrt(x*x + y*y + z*z)

        if length == 0:
            print("Ось вращения не может быть нулевой")
            return None

        x = x / length
        y = y / length
        z = z / length

        half_angle = math.radians(angle) / 2
        s = math.sin(half_angle)

        return Quaternion(
            math.cos(half_angle),
            x*s,
            y*s,
            z*s
        )

    def rotate(self, vector):
        x, y, z = vector
        v = Quaternion(0, x, y, z)
        result = self * v * self.inverse()
        return result.q[1:]


    def __repr__(self):
        return f"Quaternion{self.q}"


q1 = Quaternion(1,2,3,4)
q2 = Quaternion(1,-2,-3,4)
q6 = Quaternion(1, 1, 1, 1)

print(q1 + q2)
print(q1 * q2)
print(q1.conjugate())
print(q2.norm())

q3 = Quaternion.from_axis_angle((0, 0, 1), 90)
q4 = Quaternion.from_axis_angle((0, 1, 0), 180)
q5 = Quaternion.from_axis_angle((1, 0, 0), 90)

print(q6.inverse())
print(q6 * q6.inverse())
print(q6.inverse() is q6.inverse())

print(q3.rotate((1, 0, 0)))
print(q4.rotate((1, 0, 0)))
print(q5.rotate((0, 1, 0)))


v = (1, 0, 0)

print(q5.rotate(q3.rotate(v)))
print((q5 * q3).rotate(v))
