+++
title = "AreUnitsEqual"
api_version = "101051"
category = "General"
+++

# AreUnitsEqual

Checks if two unit tags refer to the same in-game unit.

## Signature

```lua
AreUnitsEqual(string unitTag, string secondUnitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The first unit tag to compare. |
| secondUnitTag | string | The second unit tag to compare. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| areEqual | bool | True if the unit tags refer to the same unit, false otherwise. |

## Example

```lua
-- Check if the local player is the group leader
local groupLeaderUnitTag = GetGroupLeaderUnitTag()
if AreUnitsEqual(groupLeaderUnitTag, "player") then
    d("You are the group leader.")
end
