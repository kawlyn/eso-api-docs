+++
title = "GetDigSiteNormalizedBorderPoints"
api_version = "101051"
category = "General"
+++

# GetDigSiteNormalizedBorderPoints

Returns normalized X and Z coordinates for a dig site.

## Signature

```lua
GetDigSiteNormalizedBorderPoints(*integer* _digSiteId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| digSiteId | integer | The ID of the dig site. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| normalizedX | number | The normalized X coordinate. |
| normalizedZ | number | The normalized Z coordinate. |

## Example

```lua
local digSiteId = 1
local borderPoints = { GetDigSiteNormalizedBorderPoints(digSiteId) }
for i = 1, #borderPoints, 2 do
    local x = borderPoints[i]
    local y = borderPoints[i + 1]
end
