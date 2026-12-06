+++
title = "GetGamepadBothDpadDownAndRightStickScrollIcon"
api_version = "101051"
category = "General"
+++

# GetGamepadBothDpadDownAndRightStickScrollIcon

Returns the icon string for the gamepad action involving both D-pad down and the right stick scrolling.

## Signature

```lua
GetGamepadBothDpadDownAndRightStickScrollIcon()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | string | The icon string for the gamepad action involving both D-pad down and the right stick scrolling. |

## Example

```lua
local icon = GetGamepadBothDpadDownAndRightStickScrollIcon()
zo_iconFormat(icon, 80, 40)
