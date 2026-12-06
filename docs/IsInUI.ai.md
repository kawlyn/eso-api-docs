+++
title = "IsInUI"
api_version = "101051"
category = "General"
+++

# IsInUI

Checks whether a specific UI context, such as "pregame" or "ingame", is currently active.

## Signature

```lua
IsInUI(*string* _guiName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guiName | string | The name of the UI context to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInUI | bool | True if the specified UI context is active, false otherwise. |

## Example

```lua
if IsInUI("pregame") and not IsAccountLoggedIn() then
    GAMEPAD_OPTIONS_PANEL_SCENE:AddTemporaryFragment(PREGAME_ANIMATED_BACKGROUND_FRAGMENT)
end
