+++
title = "SetCallbackOffset"
api_version = "101051"
category = "General"
+++

# SetCallbackOffset

Sets a callback function to be invoked after a specified offset duration on a timeline animation.

## Signature

```lua
SetCallbackOffset(*function* _callback_, *integer* _offset_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| callback | function | The function to invoke after the offset duration. |
| offset | integer | The time offset in seconds. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local timeline = self.wipeAnimationTimeline
timeline:SetCallbackOffset(ZO_CenterScreenAnnouncementLargeLine.ExpiringCallback, lifespan)
