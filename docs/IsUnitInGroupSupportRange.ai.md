+++
title = "IsUnitInGroupSupportRange"
api_version = "101051"
category = "Group & Instance"
+++

# IsUnitInGroupSupportRange

Checks whether the specified unit is within the support range of the player's group.

## Signature

```lua
IsUnitInGroupSupportRange(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | bool | True if the unit is in support range, false otherwise. |

## Example

```lua
local inRange = IsUnitInGroupSupportRange("player")
