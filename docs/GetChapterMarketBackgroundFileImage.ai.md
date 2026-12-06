+++
title = "GetChapterMarketBackgroundFileImage"
api_version = "101051"
category = "General"
+++

# GetChapterMarketBackgroundFileImage

Retrieves the texture file index for the market background image associated with a specific chapter upgrade ID.

## Signature

```lua
GetChapterMarketBackgroundFileImage(*integer* _chapterUpgradeId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| chapterUpgradeId | integer | The unique identifier of the chapter upgrade. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| marketBackgroundFileIndex | textureName | The texture file index for the market background image. |

## Example

```lua
local backgroundIndex = GetChapterMarketBackgroundFileImage(chapterUpgradeId)
