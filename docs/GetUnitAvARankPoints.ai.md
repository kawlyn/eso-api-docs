+++
title = "GetUnitAvARankPoints"
api_version = "101051"
category = "General"
+++

# GetUnitAvARankPoints

Returns the Alliance War Rank points for a specific unit.

## Signature

```lua
GetUnitAvARankPoints(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the target unit. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| AvARankPoints | integer | The number of Alliance War Rank points the unit has. |

## Example

```lua
local rankPoints = GetUnitAvARankPoints("player")
