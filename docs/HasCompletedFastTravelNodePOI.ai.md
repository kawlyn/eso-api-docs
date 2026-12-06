+++
title = "HasCompletedFastTravelNodePOI"
api_version = "101051"
category = "General"
+++

# HasCompletedFastTravelNodePOI

Checks if a specific fast travel node's Point of Interest (POI) has been completed.

## Signature

```lua
HasCompletedFastTravelNodePOI(luaindex nodeIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| nodeIndex | luaindex | The index of the fast travel node. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasCompletedPOI | bool | True if the POI has been completed, false otherwise. |

## Example

```lua
local descriptionText
if HasCompletedFastTravelNodePOI(nodeIndex) then
    descriptionText = poiFinishedDesc
else
    descriptionText = poiStartDesc
end
