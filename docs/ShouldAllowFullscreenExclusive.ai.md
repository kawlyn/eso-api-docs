+++
title = "ShouldAllowFullscreenExclusive"
api_version = "101051"
category = "General"
+++

# ShouldAllowFullscreenExclusive

Determines whether the user is allowed to use exclusive fullscreen mode.

## Signature

```lua
ShouldAllowFullscreenExclusive()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| shouldAllowFullscreenExclusive | bool | Determines if exclusive fullscreen mode is allowed. |

## Example

```lua
if ShouldAllowFullscreenExclusive() then
    return { FULLSCREEN_MODE_FULLSCREEN_EXCLUSIVE, FULLSCREEN_MODE_WINDOWED, FULLSCREEN_MODE_FULLSCREEN_WINDOWED, }
else
    return { FULLSCREEN_MODE_WINDOWED, FULLSCREEN_MODE_FULLSCREEN_WINDOWED, }
end
