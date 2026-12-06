+++
title = "IsActiveAbilityHotBarCategory"
api_version = "101051"
category = "General"
+++

# IsActiveAbilityHotBarCategory

Checks if the specified hotbar category is an active ability category.

## Signature

```lua
IsActiveAbilityHotBarCategory([HotBarCategory|#HotBarCategory] hotbarCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| hotbarCategory | [HotBarCategory|#HotBarCategory] | The hotbar category to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isActiveAbilityCategory | bool | True if the category is an active ability category, false otherwise. |

## Example

```lua
local isActive = IsActiveAbilityHotBarCategory(hotbarCategory)
