+++
title = "IsTargetCyclingSupportedInCurrentHousingEditorMode"
api_version = "101051"
category = "General"
+++

# IsTargetCyclingSupportedInCurrentHousingEditorMode

Checks if target cycling is supported in the current housing editor mode.

## Signature

```lua
IsTargetCyclingSupportedInCurrentHousingEditorMode()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| targetCyclingSupported | bool | Indicates whether target cycling is supported in the current housing editor mode. |

## Example

```lua
if IsTargetCyclingSupportedInCurrentHousingEditorMode() then
    EVENT_MANAGER:RegisterForUpdate("ZO_HousingEditorHud_OnEditorModeChanged", 1, self.OnUpdateHUDHandler)
end
