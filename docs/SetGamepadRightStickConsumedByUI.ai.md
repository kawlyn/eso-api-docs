+++
title = "SetGamepadRightStickConsumedByUI"
api_version = "101051"
category = "General"
+++

# SetGamepadRightStickConsumedByUI

Sets whether the gamepad right stick input is consumed by the UI system.

## Signature

```lua
SetGamepadRightStickConsumedByUI(*bool* _consumed_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| consumed | bool | Indicates whether the right stick input is consumed by the UI. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetGamepadRightStickConsumedByUI(not DIRECTIONAL_INPUT:IsAvailable(ZO_DI_RIGHT_STICK))
