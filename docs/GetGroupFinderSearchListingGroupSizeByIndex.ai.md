+++
title = "GetGroupFinderSearchListingGroupSizeByIndex"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderSearchListingGroupSizeByIndex

Returns the group size for a specific group finder search listing.

## Signature

```lua
GetGroupFinderSearchListingGroupSizeByIndex(*luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the group finder search listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| groupSize | [GroupFinderGroupSize|#GroupFinderGroupSize] | The group size for the listing. |

## Example

```lua
local size = GetGroupFinderSearchListingGroupSizeByIndex(index)
