+++
title = "BitLShift"
api_version = "101051"
category = "General"
+++

# BitLShift

Shifts the bits of an integer to the left by a specified number of bits.

## Signature

```lua
BitLShift(integer53 value, integer numBits)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| value | integer53 | The integer53 to shift. |
| numBits | integer | The number of bits to shift. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | integer53 | The shifted integer53. |

## Example

```lua
local shiftedValue = BitLShift(5, 2)
