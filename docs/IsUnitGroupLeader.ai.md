+++
title = "IsUnitGroupLeader"
api_version = "101051"
category = "Group & Instance"
+++

# IsUnitGroupLeader

Checks if the specified unit is the leader of their group.

## Signature

```lua
IsUnitGroupLeader(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the target unit. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isGroupLeader | bool | True if the unit is the group leader, otherwise false. |

## Example

```lua
local playerIsLeader = IsUnitGroupLeader("player")
if playerIsLeader then
    -- Handle leader specific logic
end
