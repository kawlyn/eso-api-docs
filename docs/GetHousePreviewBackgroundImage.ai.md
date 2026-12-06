+++
title = "GetHousePreviewBackgroundImage"
api_version = "101051"
category = "General"
+++

# GetHousePreviewBackgroundImage

Returns the background image texture name for the specified house ID.

## Signature

```lua
GetHousePreviewBackgroundImage(*integer* _houseId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | The ID of the house. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| previewBackgroundFileIndex | textureName | The background image texture name for the specified house. |

## Example

```lua
local backgroundImage = GetHousePreviewBackgroundImage(houseId)
