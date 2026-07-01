"""
测试代码 - azy_ck 仓库
简单的 Python 测试示例
"""

def add(a, b):
    """加法函数"""
    return a + b

def subtract(a, b):
    """减法函数"""
    return a - b

def multiply(a, b):
    """乘法函数"""
    return a * b

def divide(a, b):
    """除法函数"""
    if b == 0:
        raise ValueError("除数不能为零")
    return a / b

# 测试用例
class TestMath:
    def test_add(self):
        assert add(1, 2) == 3
        assert add(-1, 1) == 0
        assert add(0, 0) == 0
        print("✅ 加法测试通过")

    def test_subtract(self):
        assert subtract(5, 3) == 2
        assert subtract(10, 10) == 0
        assert subtract(0, 5) == -5
        print("✅ 减法测试通过")

    def test_multiply(self):
        assert multiply(2, 3) == 6
        assert multiply(-2, 3) == -6
        assert multiply(0, 100) == 0
        print("✅ 乘法测试通过")

    def test_divide(self):
        assert divide(6, 2) == 3
        assert divide(5, 2) == 2.5
        assert divide(0, 1) == 0
        print("✅ 除法测试通过")

    def test_divide_by_zero(self):
        try:
            divide(1, 0)
            assert False, "应该抛出异常"
        except ValueError as e:
            assert str(e) == "除数不能为零"
            print("✅ 除零异常测试通过")

if __name__ == "__main__":
    print("🧪 开始运行测试...\n")
    tester = TestMath()
    tester.test_add()
    tester.test_subtract()
    tester.test_multiply()
    tester.test_divide()
    tester.test_divide_by_zero()
    print("\n🎉 所有测试通过!")
