+++
title = "GetGroupFinderSearchListingOptionsSelectionTextByIndex"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderSearchListingOptionsSelectionTextByIndex

Returns the text for the primary and secondary options selected for a specific group finder search listing index.

## Signature

```lua
GetGroupFinderSearchListingOptionsSelectionTextByIndex(*luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the group finder search listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| primaryOption | string | The text of the primary option selected for the listing. |
| secondaryOption | string | The text of the secondary option selected for the listing. |

## Example

```lua
local primaryOptionText, secondaryOptionText = GetGroupFinderSearchListingOptionsSelectionTextByIndex(1)
