+++
title = "GetNormalizedPositionForSkyshardId"
api_version = "101051"
category = "General"
+++

# GetNormalizedPositionForSkyshardId

Returns the normalized X and Z coordinates and a boolean indicating if the skyshard is shown in the current map for the given skyshard ID.

## Signature

```lua
GetNormalizedPositionForSkyshardId(skyshardId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skyshardId | integer | The ID of the skyshard. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| normalizedX | number | The normalized X coordinate. |
| normalizedZ | number | The normalized Z coordinate. |
| isInCurrentMap | bool | True if the skyshard is shown in the current map. |

## Example

```lua
local normalizedX, normalizedZ, isInCurrentMap = GetNormalizedPositionForSkyshardId(skyshardId)
if isInCurrentMap then
    -- Logic to handle the skyshard
end
