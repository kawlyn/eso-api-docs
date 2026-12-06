+++
title = "HousingEditorRequestRestartAllFurniturePaths"
api_version = "101051"
category = "General"
+++

# HousingEditorRequestRestartAllFurniturePaths

Requests a restart of all furniture paths in the housing editor and returns a result indicating success or failure.

## Signature

```lua
HousingEditorRequestRestartAllFurniturePaths()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | HousingRequestResult | Indicates the result of the request. |

## Example

```lua
local result = HousingEditorRequestRestartAllFurniturePaths()
ZO_AlertEvent(EVENT_HOUSING_EDITOR_REQUEST_RESULT, result)
