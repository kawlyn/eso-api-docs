+++
title = "GetGroupFinderFilterGroupSizes"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderFilterGroupSizes

Returns the current group size filter flags for the Group Finder.

## Signature

```lua
GetGroupFinderFilterGroupSizes()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| groupSizes | [GroupFinderGroupSize|#GroupFinderGroupSize] | Returns the current group size filter flags. |

## Example

```lua
local sizeFlags = GetGroupFinderFilterGroupSizes()
