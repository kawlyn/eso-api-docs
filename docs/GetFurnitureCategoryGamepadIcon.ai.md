+++
title = "GetFurnitureCategoryGamepadIcon"
api_version = "101051"
category = "General"
+++

# GetFurnitureCategoryGamepadIcon

Returns the gamepad icon texture name for a specific furniture category ID.

## Signature

```lua
GetFurnitureCategoryGamepadIcon(*integer* _furnitureCategoryId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureCategoryId | integer | The ID of the furniture category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| gamepadIcon | textureName | The texture file name for the category icon on the gamepad interface. |

## Example

```lua
local icon = GetFurnitureCategoryGamepadIcon(categoryId)
