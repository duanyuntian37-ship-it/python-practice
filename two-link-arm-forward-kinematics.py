"""
周二 10.27 起手代码 —— 对应下周轻量计划
上午 10:10-11:50：Python 面向对象（Arm 类 + AppleTarget 类）
下午 14:00-14:45：平面两连杆正运动学（手算 + Python 验证）

用法：python3 tuesday-1027-starter.py
零依赖，只用标准库 math。
"""

import math


class AppleTarget:
    """一个被相机识别到的苹果目标：三维坐标 + 置信度。"""

    def __init__(self, x: float, y: float, z: float, confidence: float):
        for name, value in (("x", x), ("y", y), ("z", z)):
            if not isinstance(value, (int, float)) or math.isnan(value) or math.isinf(value):
                raise ValueError(f"{name} 必须是有限数字，得到 {value!r}")
        if not 0.0 <= confidence <= 1.0:
            raise ValueError(f"置信度必须在 0~1 之间，得到 {confidence!r}")
        self.x, self.y, self.z = float(x), float(y), float(z)
        self.confidence = float(confidence)

    def distance_from_origin(self) -> float:
        return math.sqrt(self.x ** 2 + self.y ** 2 + self.z ** 2)

    def __repr__(self) -> str:
        return (f"AppleTarget(x={self.x}, y={self.y}, z={self.z}, "
                f"confidence={self.confidence})")


class Arm:
    """平面两连杆机械臂：只管“关节角 -> 末端位置”，不管电机怎么转。"""

    def __init__(self, link1: float, link2: float):
        if link1 <= 0 or link2 <= 0:
            raise ValueError("连杆长度必须为正数")
        self.link1, self.link2 = link1, link2

    def forward_kinematics(self, theta1_deg: float, theta2_deg: float):
        """正运动学：输入两个关节角（角度制），输出末端 (x, y)。"""
        t1 = math.radians(theta1_deg)
        t2 = math.radians(theta1_deg + theta2_deg)
        x = self.link1 * math.cos(t1) + self.link2 * math.cos(t2)
        y = self.link1 * math.sin(t1) + self.link2 * math.sin(t2)
        return round(x, 4), round(y, 4)


if __name__ == "__main__":
    # ---- 上午的类：先造一个目标，再检查数据校验有没有生效 ----
    apple = AppleTarget(x=0.26, y=0.40, z=0.30, confidence=0.92)
    print("目标：", apple)
    print("离原点距离：", round(apple.distance_from_origin(), 4), "米")
    try:
        AppleTarget(x=0.26, y=0.40, z=0.30, confidence=1.5)
    except ValueError as e:
        print("校验生效，非法置信度被拦下：", e)

    # ---- 下午的运动学：手算例题 L1=0.30, L2=0.25, θ1=30°, θ2=60° ----
    # 手算：x = 0.30*cos30° + 0.25*cos90° = 0.2598 + 0 = 0.2598
    #       y = 0.30*sin30° + 0.25*sin90° = 0.15 + 0.25 = 0.40
    arm = Arm(link1=0.30, link2=0.25)
    print("手算期望：(0.2598, 0.4)")
    print("Python 算出：", arm.forward_kinematics(30, 60))

    # ---- 周二课后小练（任选其一，不用全做）----
    # 1. 把 θ1 改成 0°、θ2 改成 90°，先手算，再跑代码对答案。
    # 2. 给 Arm 加一个方法：判断末端能不能够到某个 AppleTarget 的 (x, y)。
