+++
title = "GetGroupSizeFromLFGGroupType"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupSizeFromLFGGroupType

Returns the maximum number of players allowed in a group based on the specified LFG group type.

## Signature

```lua
GetGroupSizeFromLFGGroupType(*[LFGGroupType|#LFGGroupType]* _groupType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| groupType | [LFGGroupType|#LFGGroupType] | The type of group (e.g., 4-player, 12-player). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| size | integer | The maximum group size for the specified type. |

## Example

```lua
local groupType = LFG_GROUP_TYPE_4_PLAYER
local maxGroupSize = GetGroupSizeFromLFGGroupType(groupType)
