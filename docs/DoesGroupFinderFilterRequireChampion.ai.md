+++
title = "DoesGroupFinderFilterRequireChampion"
api_version = "101051"
category = "Group & Instance"
+++

# DoesGroupFinderFilterRequireChampion

Returns a boolean value indicating whether the Group Finder champion filter is currently required or enabled.

## Signature

```lua
DoesGroupFinderFilterRequireChampion()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| setState | bool | Returns true if the champion filter is required or enabled, otherwise false. |

## Example

```lua
local isRequired = DoesGroupFinderFilterRequireChampion()
self.championTextBox:SetHidden(not isRequired)
