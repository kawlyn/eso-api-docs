+++
title = "GetGroupFinderSearchListingCategoryByIndex"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderSearchListingCategoryByIndex

Retrieves the category for a specific group finder search listing index.

## Signature

```lua
GetGroupFinderSearchListingCategoryByIndex(*luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the group finder search listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| category | [GroupFinderCategory|#GroupFinderCategory] | The category of the group finder search listing. |

## Example

```lua
local category = GetGroupFinderSearchListingCategoryByIndex(1)
