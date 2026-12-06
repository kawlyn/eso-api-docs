+++
title = "BitNot"
api_version = "101051"
category = "General"
+++

# BitNot

Performs a bitwise NOT operation on the specified value, considering the specified number of bits.

## Signature

```lua
BitNot(integer53 value, integer numBits)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| value | integer53 | The integer53 value to invert. |
| numBits | integer | The number of bits to consider for the operation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | integer53 | The resulting integer53 value after the bitwise NOT operation. |

## Example

```lua
local flagInverse = BitNot(flag, ZO_INTEGER_53_MAX_BITS)
