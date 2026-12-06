+++
title = "GetUnitLevel"
api_version = "101051"
category = "General"
+++

# GetUnitLevel

Returns the level of the specified unit.

## Signature

```lua
GetUnitLevel(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the unit to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer | The level of the specified unit. |

## Example

```lua
local playerLevel = GetUnitLevel("player")
if playerLevel < 50 then
    print("Player is below level 50")
end
