+++
title = "BitOr"
api_version = "101051"
category = "General"
+++

# BitOr

Performs a bitwise OR operation between two integer values and returns the resulting integer.

## Signature

```lua
BitOr(integer53 valueA, integer53 valueB)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| valueA | integer53 | The first integer value. |
| valueB | integer53 | The second integer value. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | integer53 | The integer result of the bitwise OR operation. |

## Example

```lua
local flags = 0
local newFlag = 4
local combined = BitOr(flags, newFlag)
