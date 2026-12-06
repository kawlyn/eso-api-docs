+++
title = "CanTrack"
api_version = "101051"
category = "General"
+++

# CanTrack

Checks if tracking is permitted for the specified data type and parameters.

## Signature

```lua
CanTrack(trackType, param1, param2)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| trackType | [#TrackedDataType](#TrackedDataType) | The type of data to track. |
| param1 | integer | First integer parameter. |
| param2 | integer | Second integer parameter. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canTrack | bool | True if tracking is allowed, false otherwise. |

## Example

```lua
if not CanTrack(trackType, arg1, arg2) then
    return false
end
