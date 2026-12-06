+++
title = "GetNumFastTravelNodes"
api_version = "101051"
category = "General"
+++

# GetNumFastTravelNodes

Returns the total number of fast travel nodes available in the current zone.

## Signature

```lua
GetNumFastTravelNodes()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numFastTravelNodes | integer | The total number of fast travel nodes available. |

## Example

```lua
local numFastTravelNodes = GetNumFastTravelNodes()
for nodeIndex = 1, numFastTravelNodes do
    local known, name, normalizedX, normalizedY, icon, glowIcon, poiType, isLocatedInCurrentMap, linkedCollectibleIsLocked = GetFastTravelNodeInfo(nodeIndex)
end
