+++
title = "GetTamrielTomeIntroBackgroundFileIndex"
api_version = "101051"
category = "General"
+++

# GetTamrielTomeIntroBackgroundFileIndex

Returns the file index of the intro background texture for a specific Tamriel Tome.

## Signature

```lua
GetTamrielTomeIntroBackgroundFileIndex(tamrielTomeId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tamrielTomeId | integer | The ID of the Tamriel Tome. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| introFileIndex | textureName | The file index of the intro background texture. |

## Example

```lua
local seasonTextureFile = GetTamrielTomeIntroBackgroundFileIndex(tamrielTomeId)
self.seasonImageTexture:SetTexture(seasonTextureFile)
