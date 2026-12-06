+++
title = "GetGroupFinderSearchListingLeaderDisplayNameByIndex"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderSearchListingLeaderDisplayNameByIndex

Returns the display name of the leader for a specific group finder search listing index.

## Signature

```lua
GetGroupFinderSearchListingLeaderDisplayNameByIndex(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the group finder search listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the leader. |

## Example

```lua
return GetGroupFinderSearchListingLeaderDisplayNameByIndex(self:GetListingIndex())
