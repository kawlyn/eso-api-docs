+++
title = "GetTributePatronCategoryGamepadIcon"
api_version = "101051"
category = "General"
+++

# GetTributePatronCategoryGamepadIcon

Returns the gamepad icon texture name for the specified tribute patron category.

## Signature

```lua
GetTributePatronCategoryGamepadIcon(*integer* _categoryId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryId | integer | The tribute patron category ID. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| gamepadIcon | textureName | The gamepad icon texture name. |

## Example

```lua
local icon = GetTributePatronCategoryGamepadIcon(categoryId)
