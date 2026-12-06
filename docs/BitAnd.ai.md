+++
title = "BitAnd"
api_version = "101051"
category = "General"
+++

# BitAnd

Returns the bitwise AND of two integer values.

## Signature

```lua
BitAnd(integer53 valueA, integer53 valueB)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| valueA | integer53 | The first integer value. |
| valueB | integer53 | The second integer value. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | integer53 | The bitwise AND of valueA and valueB. |

## Example

```lua
local mask = 0xF
local flag = 0x5
local result = BitAnd(mask, flag)  -- Returns 5
