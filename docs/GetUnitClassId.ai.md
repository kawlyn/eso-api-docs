+++
title = "GetUnitClassId"
api_version = "101051"
category = "General"
+++

# GetUnitClassId

Returns the class ID for the specified unit.

## Signature

```lua
GetUnitClassId(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the character. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| classId | integer | The integer ID of the unit's class. |

## Example

```lua
local playerClassId = GetUnitClassId("player")
if playerClassId == 1 then
    print("You are a Dragonknight")
end
