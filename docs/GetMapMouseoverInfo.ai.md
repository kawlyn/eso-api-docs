+++
title = "GetMapMouseoverInfo"
api_version = "101051"
category = "General"
+++

# GetMapMouseoverInfo

Retrieves information about the map element located at the specified normalized mouse coordinates.

## Signature

```lua
GetMapMouseoverInfo(number normalizedMouseX, number normalizedMouseY)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| normalizedMouseX | number | None |
| normalizedMouseY | number | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| locationName | string | None |
| textureFile | string | None |
| textureWidthNormalized | number | None |
| textureHeightNormalized | number | None |
| textureXOffsetNormalized | number | None |
| textureYOffsetNormalized | number | None |
| mapId | integer | None |

## Example

```lua
local normalizedMouseX = 0.5
local normalizedMouseY = 0.5
local locationName, textureFile, textureWidthNormalized, textureHeightNormalized, textureXOffsetNormalized, textureYOffsetNormalized, mapId = GetMapMouseoverInfo(normalizedMouseX, normalizedMouseY)
