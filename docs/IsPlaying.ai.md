+++
title = "IsPlaying"
api_version = "101051"
category = "General"
+++

# IsPlaying

Checks if a timeline is currently playing.

## Signature

```lua
IsPlaying()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPlaying | bool | Returns true if the timeline is playing, false otherwise. |

## Example

```lua
if timeline:IsPlaying() then
    -- Logic to handle the playing timeline
end
