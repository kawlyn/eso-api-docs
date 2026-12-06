+++
title = "SetGroupFinderFilterGroupSizeFlags"
api_version = "101051"
category = "Group & Instance"
+++

# SetGroupFinderFilterGroupSizeFlags

Sets the group size filter flags for the group finder.

## Signature

```lua
SetGroupFinderFilterGroupSizeFlags([GroupFinderGroupSize|#GroupFinderGroupSize] groupSizes)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| groupSizes | [GroupFinderGroupSize|#GroupFinderGroupSize] | Sets the group size filter flags. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local sizeFlags = 0
SetGroupFinderFilterGroupSizeFlags(sizeFlags)
