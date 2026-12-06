+++
title = "GetItemSetCollectionCategoryGamepadIcon"
api_version = "101051"
category = "General"
+++

# GetItemSetCollectionCategoryGamepadIcon

Returns the gamepad icon texture name for a specific item set collection category ID.

## Signature

```lua
GetItemSetCollectionCategoryGamepadIcon(*integer* _categoryId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryId | integer | The ID of the item set collection category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| gamepadIcon | textureName | The texture name for the gamepad icon. |

## Example

```lua
local icon = GetItemSetCollectionCategoryGamepadIcon(categoryId)
