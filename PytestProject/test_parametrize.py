import pytest

# @pytest.mark.parametrize("num",[10,20,30,40,50])
# def test_one(num):
#     # assert num >100 ,"should be greater than 100"
#      assert num-10==0,"not equal to zero"

@pytest.mark.parametrize("str",['IU','Kim Taehyung','Jeon Jungkook','Park Jimin'])
def test_name(str):
    assert len(str) >=4,"name should have greater than four letters"


@pytest.mark.parametrize("var1,var2",[[1,2],[3,4]])
def test_two(var1,var2):
    assert var1!=var2

@pytest.mark.parametrize("username,password",[('Admin','admin123'),('Admin','Admin123'),('KTVJK','KTVJK123'),('abc','abc123')])
def test_login(username,password):
    assert len(username) >=5,"username should have greater than four letters"
    # assert username in password,'not present'



