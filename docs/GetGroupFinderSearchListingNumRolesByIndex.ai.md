+++
title = "GetGroupFinderSearchListingNumRolesByIndex"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderSearchListingNumRolesByIndex

Returns the number of roles for a specific group finder search listing.

## Signature

```lua
GetGroupFinderSearchListingNumRolesByIndex(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the group finder search listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numRoles | integer | The number of roles for the listing. |

## Example

```lua
local listingIndex = 1
local numRoles = GetGroupFinderSearchListingNumRolesByIndex(listingIndex)
