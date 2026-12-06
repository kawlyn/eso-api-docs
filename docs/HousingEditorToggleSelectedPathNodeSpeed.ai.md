+++
title = "HousingEditorToggleSelectedPathNodeSpeed"
api_version = "101051"
category = "General"
+++

# HousingEditorToggleSelectedPathNodeSpeed

Toggles the speed setting for the currently selected path node in the housing editor.

## Signature

```lua
HousingEditorToggleSelectedPathNodeSpeed()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [HousingRequestResult|#HousingRequestResult] | A result indicating the success or failure of the speed toggle request. |

## Example

```lua
local result = HousingEditorToggleSelectedPathNodeSpeed()
ZO_AlertEvent(EVENT_HOUSING_EDITOR_REQUEST_RESULT, result)
self:UpdateKeybinds()
