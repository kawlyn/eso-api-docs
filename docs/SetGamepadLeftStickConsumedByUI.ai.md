+++
title = "SetGamepadLeftStickConsumedByUI"
api_version = "101051"
category = "General"
+++

# SetGamepadLeftStickConsumedByUI

Sets whether the gamepad left stick input is consumed by the UI.

## Signature

```lua
SetGamepadLeftStickConsumedByUI(bool consumed)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| consumed | bool | True to consume input, false otherwise. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetGamepadLeftStickConsumedByUI(not DIRECTIONAL_INPUT:IsAvailable(ZO_DI_LEFT_STICK))
