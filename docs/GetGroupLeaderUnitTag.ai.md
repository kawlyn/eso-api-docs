+++
title = "GetGroupLeaderUnitTag"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupLeaderUnitTag

Returns the unit tag of the current group leader.

## Signature

```lua
GetGroupLeaderUnitTag()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| leaderUnitTag | string | The unit tag of the current group leader. |

## Example

```lua
local groupLeaderUnitTag = GetGroupLeaderUnitTag()
local groupLeaderZoneName = GetUnitZone(groupLeaderUnitTag)
