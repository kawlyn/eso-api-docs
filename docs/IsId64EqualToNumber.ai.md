+++
title = "IsId64EqualToNumber"
api_version = "101051"
category = "General"
+++

# IsId64EqualToNumber

Compares an ID64 value to a number and returns true if they are equal.

## Signature

```lua
IsId64EqualToNumber(id64 id, integer53 number)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| id | id64 | The ID64 value to compare. |
| number | integer53 | The number value to compare against. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| areEqual | bool | True if the ID64 equals the number, false otherwise. |

## Example

```lua
local targetFurnitureId = 12345678901234567890
local hasValidTarget = not IsId64EqualToNumber(targetFurnitureId, 0)
if hasValidTarget then
    print("Target is valid")
end
