+++
title = "IsTrackingDataAvailable"
api_version = "101051"
category = "General"
+++

# IsTrackingDataAvailable

Checks if tracking data is available for the quest tracker.

## Signature

```lua
IsTrackingDataAvailable()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isAvailable | bool | True if tracking data is available, false otherwise. |

## Example

```lua
if IsTrackingDataAvailable() then
    print("Tracking data is available")
end
