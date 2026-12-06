+++
title = "RefreshSettings"
api_version = "101051"
category = "General"
+++

# RefreshSettings

Refreshes the settings for the options panel when the window is shown.

## Signature

```lua
RefreshSettings()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
OPTIONS_WINDOW_FRAGMENT:RegisterCallback("StateChange", function(oldState, newState)
    if newState == SCENE_FRAGMENT_SHOWING then
        RefreshSettings()
        self:UpdateAllPanelOptions(SAVE_CURRENT_VALUES)
    end
end)
