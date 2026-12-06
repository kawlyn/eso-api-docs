+++
title = "CompareId64s"
api_version = "101051"
category = "General"
+++

# CompareId64s

Compares two 64-bit identifiers and returns an integer indicating their relative order.

## Signature

```lua
CompareId64s(*id64* _firstId_, *id64* _secondId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| firstId | id64 | None |
| secondId | id64 | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | integer | None |

## Example

```lua
local id1 = 12345678901234567890
local id2 = 98765432109876543210
local compareResult = CompareId64s(id1, id2)
