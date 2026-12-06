+++
title = "SetGroupFinderFilterRequiresChampion"
api_version = "101051"
category = "Group & Instance"
+++

# SetGroupFinderFilterRequiresChampion

Sets whether the group finder filter requires champion points.

## Signature

```lua
SetGroupFinderFilterRequiresChampion(*bool* _setState_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| setState | bool | A boolean value indicating the new state of the champion requirement filter. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local isChecked = true
SetGroupFinderFilterRequiresChampion(isChecked)
