+++
title = "IsInteractVOPlaying"
api_version = "101051"
category = "General"
+++

# IsInteractVOPlaying

Checks whether an interaction voice-over is currently playing.

## Signature

```lua
IsInteractVOPlaying()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPlaying | bool | Returns true if an interaction voice-over is currently playing. |

## Example

```lua
if not IsInteractVOPlaying() then
    self.replayButton:SetEnabled(true)
end
