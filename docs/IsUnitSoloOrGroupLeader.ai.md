+++
title = "IsUnitSoloOrGroupLeader"
api_version = "101051"
category = "Group & Instance"
+++

# IsUnitSoloOrGroupLeader

Checks if the specified unit is solo or the group leader.

## Signature

```lua
IsUnitSoloOrGroupLeader(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isSoloOrGroupLeader | bool | True if the unit is solo or the group leader, false otherwise. |

## Example

```lua
return IsGroupModificationAvailable() and not self:SelectedDataIsPlayer() and IsUnitSoloOrGroupLeader("player")
