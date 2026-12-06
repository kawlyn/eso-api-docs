+++
title = "HousingEditorToggleSelectedPathNodeDelayTime"
api_version = "101051"
category = "General"
+++

# HousingEditorToggleSelectedPathNodeDelayTime

Toggles the delay time for the selected path node in the housing editor and returns a result indicating the outcome.

## Signature

```lua
HousingEditorToggleSelectedPathNodeDelayTime()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [HousingRequestResult|#HousingRequestResult] | The result of the toggle operation. |

## Example

```lua
local result = HousingEditorToggleSelectedPathNodeDelayTime()
ZO_AlertEvent(EVENT_HOUSING_EDITOR_REQUEST_RESULT, result)
