+++
title = "SetGroupFinderFilterPlaystyleFlags"
api_version = "101051"
category = "Group & Instance"
+++

# SetGroupFinderFilterPlaystyleFlags

Sets the playstyle flags for the group finder filter.

## Signature

```lua
SetGroupFinderFilterPlaystyleFlags([GroupFinderPlaystyle|#GroupFinderPlaystyle] playstyles)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| playstyles | GroupFinderPlaystyle | A bitmask of playstyle flags to set for the group finder filter. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local playstyleFlags = 0
SetGroupFinderFilterPlaystyleFlags(playstyleFlags)
