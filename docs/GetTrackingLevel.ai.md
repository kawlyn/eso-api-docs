+++
title = "GetTrackingLevel"
api_version = "101051"
category = "General"
+++

# GetTrackingLevel

Returns the tracking level for a specific tracked data type and index.

## Signature

```lua
GetTrackingLevel(*[TrackedDataType|#TrackedDataType]* _trackType_, *integer* _param1_, *integer* _param2_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| trackType | [TrackedDataType|#TrackedDataType] | The type of tracked data. |
| param1 | integer | The index or identifier of the tracked item. |
| param2 | integer | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| trackingLevel | [TrackingLevel|#TrackingLevel] | The tracking level for the specified data type and index. |

## Example

```lua
local trackingLevel = GetTrackingLevel(TRACK_TYPE_QUEST, questIndex)
