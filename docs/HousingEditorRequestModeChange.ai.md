+++
title = "HousingEditorRequestModeChange"
api_version = "101051"
category = "General"
+++

# HousingEditorRequestModeChange

Requests a change to a specific housing editor mode.

## Signature

```lua
HousingEditorRequestModeChange(*[HousingEditorMode|#HousingEditorMode]* _mode_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| mode | [HousingEditorMode|#HousingEditorMode] | The target housing editor mode to switch to. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [HousingRequestResult|#HousingRequestResult] | The result of the mode change request. |

## Example

```lua
if GetHousingEditorMode() ~= HOUSING_EDITOR_MODE_SELECTION then
    SCENE_MANAGER:ShowBaseScene()

    if HousingEditorRequestModeChange(HOUSING_EDITOR_MODE_SELECTION) ~= HOUSING_REQUEST_RESULT_SUCCESS then
        return false
    end
end
