+++
title = "SetGroupFinderFilterCategory"
api_version = "101051"
category = "Group & Instance"
+++

# SetGroupFinderFilterCategory

Sets the category filter for the group finder search and determines if the search can be canceled.

## Signature

```lua
SetGroupFinderFilterCategory([GroupFinderCategory|#GroupFinderCategory] category, bool isCancelable)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| category | [GroupFinderCategory|#GroupFinderCategory] | The category to filter the group finder search by. |
| isCancelable | bool | Whether the current search can be canceled or reset. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetGroupFinderFilterCategory(GROUP_FINDER_CATEGORY_DUNGEON, true)
