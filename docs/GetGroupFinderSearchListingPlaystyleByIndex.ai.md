+++
title = "GetGroupFinderSearchListingPlaystyleByIndex"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderSearchListingPlaystyleByIndex

Retrieves the playstyle of a group finder search listing based on the provided index.

## Signature

```lua
GetGroupFinderSearchListingPlaystyleByIndex(*luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the group finder search listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| playstyle | GroupFinderPlaystyle | The playstyle of the group finder search listing. |

## Example

```lua
local playstyle = GetGroupFinderSearchListingPlaystyleByIndex(1)
