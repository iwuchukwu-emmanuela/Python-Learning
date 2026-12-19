from typing import Union, Optional

def division(a: int, b: Optional[int]) -> Union[int, float, None]:
    if b is None:
        return a
    if b != 0:
        return a / b

    return None

def test_unpack(input_val: list[str], index: int) -> tuple[str, int]:
    return (input_val[index], index)

return_val = division(1, 2)
print(return_val)

return_val = division(1, 0)
print(return_val)

unpacked_val = test_unpack(["val_1"], 0)
print(unpacked_val)


