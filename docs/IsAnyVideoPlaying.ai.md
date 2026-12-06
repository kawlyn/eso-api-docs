+++
title = "IsAnyVideoPlaying"
api_version = "101051"
category = "General"
+++

# IsAnyVideoPlaying

Checks if any video is currently playing in the background.

## Signature

```lua
IsAnyVideoPlaying()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPlaying | bool | True if a video is playing, false otherwise. |

## Example

```lua
if IsAnyVideoPlaying() then
    return
end
