+++
title = "WasGamepadLeftStickConsumedByOverlay"
api_version = "101051"
category = "General"
+++

# WasGamepadLeftStickConsumedByOverlay

Checks whether the gamepad left stick input is currently being consumed by an overlay.

## Signature

```lua
WasGamepadLeftStickConsumedByOverlay()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| consumed | bool | Indicates whether the gamepad left stick input is currently being consumed by an overlay. |

## Example

```lua
local consumed = WasGamepadLeftStickConsumedByOverlay()
