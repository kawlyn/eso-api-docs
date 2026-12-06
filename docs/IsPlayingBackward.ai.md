+++
title = "IsPlayingBackward"
api_version = "101051"
category = "General"
+++

# IsPlayingBackward

Checks if a timeline is playing backward.

## Signature

```lua
IsPlayingBackward()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| reversed | bool | `true` if the timeline is playing backward, `false` otherwise. |

## Example

```lua
if timeline:IsPlayingBackward() then
    -- Handle backward playback
end
