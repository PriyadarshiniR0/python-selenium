import pytest

class TestCalculator:
    a=50
    b=50

    @pytest.mark.skip(reason="This test case is working fine")
    def test_add(self):
        assert self.a+ self.b !=0,"the sum should not be equal to zero"

    # @pytest.mark.skipif(b==0,reason="This test case is working fine")
    # def test_add(self):
    #     assert self.a + self.b == 0, "the sum should not be equal to zero"

    @pytest.mark.xfail(reason="This test case answer for substraction should not be zero")
    def test_sub(self):
        assert self.a-self.b !=0,"the substraction should not leads to zero "

    def test_mul(self):
        assert self.a*self.b < 50,"the product of numbers leads to hundred"

    @pytest.mark.skipif(b==0,reason="denominator should not be zero")
    def test_div(self) :
        assert self.a/self.b,"The Quotient is 1"


