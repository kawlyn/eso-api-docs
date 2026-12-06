+++
title = "GetGroupFinderSearchListingRoleStatusCount"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderSearchListingRoleStatusCount

Returns the desired and attained counts for a specific role in a group finder search listing.

## Signature

```lua
GetGroupFinderSearchListingRoleStatusCount(luaindex index, [LFGRole|#LFGRole] role)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the group finder search listing. |
| role | [LFGRole|#LFGRole] | The role to query the status count for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| desiredCount | integer | The number of players with the desired role status. |
| attainedCount | integer | The number of players with the attained role status. |

## Example

```lua
local index = self:GetListingIndex()
local role = LFGRole.Tank
local desiredCount, attainedCount = GetGroupFinderSearchListingRoleStatusCount(index, role)
