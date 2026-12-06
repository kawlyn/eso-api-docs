+++
title = "GetDigSiteNormalizedCenterPosition"
api_version = "101051"
category = "General"
+++

# GetDigSiteNormalizedCenterPosition

Returns the normalized center position (X and Z) of a dig site and whether it is currently shown on the map.

## Signature

```lua
GetDigSiteNormalizedCenterPosition(*integer* _digSiteId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| digSiteId | integer | Identifies the dig site to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| normalizedX | number | The normalized X coordinate of the dig site center. |
| normalizedZ | number | The normalized Z coordinate of the dig site center. |
| isShownInCurrentMap | bool | A boolean indicating if the dig site is visible on the current map. |

## Example

```lua
local centerX, centerZ, isShownInCurrentMap = GetDigSiteNormalizedCenterPosition(digSiteId)
if isShownInCurrentMap then
    -- Logic to handle the normalized coordinates
end
