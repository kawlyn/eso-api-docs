+++
title = "SetPlaybackLoopsRemaining"
api_version = "101051"
category = "General"
+++

# SetPlaybackLoopsRemaining

Sets the number of times a timeline will loop before stopping playback.

## Signature

```lua
SetPlaybackLoopsRemaining(*integer* _loopsRemaining_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| loopsRemaining | integer | The number of remaining loops. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
self.warningLoop:SetPlaybackLoopsRemaining(LOOP_INDEFINITELY)
