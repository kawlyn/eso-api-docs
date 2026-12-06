+++
title = "GetGroupFinderSearchListingJoinabilityResult"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderSearchListingJoinabilityResult

Returns the joinability result for a specific group finder search listing.

## Signature

```lua
GetGroupFinderSearchListingJoinabilityResult(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the group finder search listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| joinabilityResult | GroupFinderActionResult | The result of the joinability check. |

## Example

```lua
local result = GetGroupFinderSearchListingJoinabilityResult(listingIndex)
