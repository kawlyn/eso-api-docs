+++
title = "GetQuestPinTypeForTrackingLevel"
api_version = "101051"
category = "General"
+++

# GetQuestPinTypeForTrackingLevel

Returns the appropriate pin type for a quest based on the provided pin type and tracking level.

## Signature

```lua
GetQuestPinTypeForTrackingLevel([MapDisplayPinType] pinType, [TrackingLevel] trackingLevel)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| pinType | MapDisplayPinType | The pin type to evaluate. |
| trackingLevel | TrackingLevel | The tracking level of the quest. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| pinTypeForTrackingLevel | MapDisplayPinType | The resulting pin type adjusted for the tracking level. |

## Example

```lua
local trackingLevel = GetTrackingLevel(TRACK_TYPE_QUEST, 1)
local currentPinType = MAP_PIN_TYPE_QUEST
local newPinType = GetQuestPinTypeForTrackingLevel(currentPinType, trackingLevel)
