+++
title = "GetLoreBookOverrideImageFromBookId"
api_version = "101051"
category = "General"
+++

# GetLoreBookOverrideImageFromBookId

Retrieves an override image and its title position for a specific lore book ID.

## Signature

```lua
GetLoreBookOverrideImageFromBookId(*integer* _bookId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bookId | integer | The ID of the lore book. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| overrideImage | textureName:nilable | The name of the texture to use as an override image, or nil if no override exists. |
| overrideImageTitlePosition | [AnchorPosition|#AnchorPosition]:nilable | The anchor position for the title of the override image, or nil if no override exists. |

## Example

```lua
local overrideImage, overrideImageTitlePosition = GetLoreBookOverrideImageFromBookId(bookId)
