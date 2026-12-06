+++
title = "IsGroupFinderCategoryAvailable"
api_version = "101051"
category = "Group & Instance"
+++

# IsGroupFinderCategoryAvailable

Checks if a specific category is available for selection in the Group Finder interface.

## Signature

```lua
IsGroupFinderCategoryAvailable(*[GroupFinderCategory|#GroupFinderCategory]* _category_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| category | [GroupFinderCategory|#GroupFinderCategory] | The category to check for availability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isAvailable | bool | True if the category is available, false otherwise. |

## Example

```lua
return IsGroupFinderCategoryAvailable(category)
