+++
title = "TravelToKeep"
api_version = "101051"
category = "General"
+++

# TravelToKeep

Teleports the player to a specific keep.

## Signature

```lua
TravelToKeep(*integer* _destinationKeepId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| destinationKeepId | integer | The ID of the destination keep. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
if canTravelToKeep then
    PlaySound(SOUNDS.MAP_WAYSHRINE_KEEP_TELEPORT)
    TravelToKeep(keepId)
    ZO_WorldMap_HideWorldMap()
end
